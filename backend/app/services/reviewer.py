# backend/app/services/reviewer.py

import os
from transformers import pipeline
import json
import re
# Use a relative import to be safe
from .summarizer import summarize_text_service

# Lazy load the pipeline to avoid slow startup
reviewer_pipeline = None
REVIEWER_MODEL = os.getenv("REVIEWER_MODEL", "t5-small")

def get_reviewer_pipeline():
    global reviewer_pipeline
    if reviewer_pipeline is None:
        print("Loading review model (this may take a moment)...")
        reviewer_pipeline = pipeline(
            "text2text-generation",
            model=REVIEWER_MODEL,
            device=-1,
        )
    return reviewer_pipeline

def _get_review_for_criterion(text: str, criterion: str) -> dict:
    """
    A helper function to generate a review for a single criterion.
    This prompt is a direct command, which is more reliable.
    """
    # --- THIS IS THE FINAL FIX: A MORE DIRECT PROMPT ---
    prompt = f"""
    Review the following text based on the criterion: "{criterion}".
    Provide a score from 1 to 10 and one sentence of constructive feedback.
    
    Your response MUST be only a single JSON object in the format: {{"score": <score_int>, "feedback": "<feedback_string>"}}

    Text to review:
    ---
    {text}
    ---
    """
    try:
        reviewer = get_reviewer_pipeline()
        generated_text = reviewer(
            prompt,
            max_length=96,
            do_sample=False,
        )[0]["generated_text"]
        
        json_match = re.search(r'\{.*\}', generated_text, re.DOTALL)
        if json_match:
            json_string = json_match.group(0)
            return json.loads(json_string)
        else:
            print(f"Warning: Could not parse JSON for criterion '{criterion}'. Raw output: {generated_text}")
            return {"score": 0, "feedback": "AI failed to generate valid feedback."}
    except Exception as e:
        print(f"Error generating review for '{criterion}': {e}")
        return {"score": 0, "feedback": "An error occurred during AI generation."}


def review_text_service(text: str) -> dict:
    """
    Summarizes the text first, then generates a rubric-based review by
    calling the AI for each criterion individually.
    """
    print("--- Original text is too long. Summarizing first... ---")
    summary_text = summarize_text_service(text)
    print("--- Summarization complete. Now reviewing the summary. ---")

    criteria = ["Clarity", "Originality", "Structure", "References"]
    review_data = {}

    for criterion in criteria:
        print(f"--- Reviewing for {criterion}... ---")
        review_data[criterion.lower()] = _get_review_for_criterion(summary_text, criterion)

    return review_data
