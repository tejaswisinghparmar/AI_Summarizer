# backend/app/api/routes_review.py

from fastapi import APIRouter, HTTPException
from ..core.schemas import ReviewRequest, ReviewResponse, RubricItem
# 1. Import our new AI service function
from ..services.reviewer import review_text_service

router = APIRouter()

@router.post("/review", response_model=ReviewResponse, tags=["Review"])
async def review_text(request: ReviewRequest):
    """
    Accepts essay text and returns a rubric-based review.
    """
    try:
        # 2. Call the AI service to get the review data as a dictionary
        review_data = review_text_service(request.text)

        if "error" in review_data:
            raise HTTPException(status_code=500, detail=review_data["error"])

        # 3. Use the dictionary to build the final Pydantic response object
        return ReviewResponse(
            clarity=RubricItem(**review_data.get("clarity")),
            originality=RubricItem(**review_data.get("originality")),
            structure=RubricItem(**review_data.get("structure")),
            references=RubricItem(**review_data.get("references"))
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {e}")