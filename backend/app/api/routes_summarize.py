# backend/app/api/routes_summarize.py

from fastapi import APIRouter, HTTPException
from ..core.schemas import SummarizeRequest
# 1. Import our new AI service function
from ..services.summarizer import summarize_text_service

router = APIRouter()

@router.post("/summarize", tags=["Summarization"])
async def summarize_text(request: SummarizeRequest):
    """
    Accepts text and returns a structured summary.
    """
    try:
        # 2. Call the service function with the text from the request
        summary = summarize_text_service(request.text)

        # 3. Return the generated summary
        # Note: Our simple service returns one block of text.
        # We can enhance it later to create the structured summary.
        return {
            "original_text_length": len(request.text),
            "summary": summary
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {e}")