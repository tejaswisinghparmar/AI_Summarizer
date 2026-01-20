from pydantic import BaseModel

# --- Request Models ---
class SummarizeRequest(BaseModel):
    text: str

class ReviewRequest(BaseModel):
    text: str

# --- Response Models ---
class RubricItem(BaseModel):
    score: int
    feedback: str

class ReviewResponse(BaseModel):
    """The final structured review response."""
    clarity: RubricItem
    originality: RubricItem
    structure: RubricItem
    references: RubricItem