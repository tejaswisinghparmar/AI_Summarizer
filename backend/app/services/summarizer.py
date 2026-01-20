# backend/app/services/summarizer.py

import os
import re
import threading
import time
from transformers import pipeline

# Lazy load the pipeline to avoid slow startup
summarizer_pipeline = None
summarizer_loading = False
summarizer_load_error = None
summarizer_lock = threading.Lock()

SUMMARIZER_MODEL = os.getenv("SUMMARIZER_MODEL", "sshleifer/distilbart-cnn-12-6")
MODEL_LOAD_TIMEOUT_SECONDS = float(os.getenv("SUMMARIZER_LOAD_TIMEOUT_SECONDS", "60"))
MAX_INPUT_CHARS = int(os.getenv("SUMMARIZER_MAX_INPUT_CHARS", "5000"))
MAX_CHUNKS = int(os.getenv("SUMMARIZER_MAX_CHUNKS", "12"))

def _load_summarizer_pipeline():
    global summarizer_pipeline, summarizer_load_error, summarizer_loading
    try:
        print("Loading summarization model (this may take a moment)...")
        summarizer_pipeline = pipeline(
            "summarization",
            model=SUMMARIZER_MODEL,
            device=-1,
        )
        summarizer_load_error = None
    except Exception as exc:
        summarizer_load_error = exc
        summarizer_pipeline = None
        print(f"Summarization model failed to load: {exc}")
    finally:
        summarizer_loading = False


def get_summarizer_pipeline(wait: bool = False, timeout: float | None = None):
    global summarizer_loading
    if summarizer_pipeline is not None:
        return summarizer_pipeline

    with summarizer_lock:
        if summarizer_pipeline is not None:
            return summarizer_pipeline
        if not summarizer_loading:
            summarizer_loading = True
            threading.Thread(target=_load_summarizer_pipeline, daemon=True).start()

    if not wait:
        return None

    start_time = time.time()
    while summarizer_loading:
        if timeout is not None and (time.time() - start_time) >= timeout:
            break
        time.sleep(0.1)

    return summarizer_pipeline


def _fallback_summary(text: str, max_sentences: int = 4) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return ""
    sentences = re.split(r"(?<=[.!?])\s+", cleaned)
    fallback = " ".join(sentences[:max_sentences]).strip()
    return fallback if fallback else cleaned[:400]

def summarize_text_service(text: str) -> str:
    """
    Summarizes the text by breaking it into chunks and, if necessary, creating
    a final executive summary of the combined chunk summaries.
    """
    try:
        # --- STEP 1: Summarize the document in chunks ---
        if not text or not text.strip():
            return ""

        text = text.strip()
        if len(text) > MAX_INPUT_CHARS:
            text = text[:MAX_INPUT_CHARS]

        summarizer = get_summarizer_pipeline(wait=True, timeout=MODEL_LOAD_TIMEOUT_SECONDS)
        if summarizer is None:
            fallback = _fallback_summary(text)
            if summarizer_load_error:
                return f"(Fallback summary: model unavailable) {fallback}"
            return f"(Fallback summary while model loads) {fallback}"

        # Heuristic lengths (in tokens) based on input size
        input_len = len(text)
        base_max = min(200, max(60, input_len // 6))
        base_min = min(80, max(20, input_len // 12))
        max_chunk_length = 800

        chunks = [text[i:i + max_chunk_length] for i in range(0, len(text), max_chunk_length)]
        if len(chunks) > MAX_CHUNKS:
            chunks = chunks[:MAX_CHUNKS]
        
        chunk_summaries = []
        for chunk in chunks:
            # We add a check to make sure the chunk isn't too short
            if len(chunk) < 40:
                continue

            try:
                summary = summarizer(
                    chunk,
                    max_length=base_max,
                    min_length=base_min,
                    do_sample=False,
                    truncation=True,
                )[0]["summary_text"]
                chunk_summaries.append(summary)
            except Exception as exc:
                print(f"Chunk summarization failed: {exc}")
            
        combined_summary = " ".join(chunk_summaries).strip()
        if not combined_summary:
            return _fallback_summary(text)

        print("--- Creating final executive summary... ---")
        final_summary = summarizer(
            combined_summary,
            max_length=min(160, base_max),
            min_length=min(60, base_min),
            do_sample=False,
            truncation=True,
        )[0]["summary_text"]

        # If model returns the original text, fall back to the chunk summary
        if final_summary.strip() == combined_summary.strip():
            return combined_summary

        return final_summary
        
    except Exception as e:
        # Provide a more descriptive error message and fallback
        print(f"Summarization error: {e}")
        return _fallback_summary(text)

