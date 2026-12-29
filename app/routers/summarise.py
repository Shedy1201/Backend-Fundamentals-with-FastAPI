
from fastapi import APIRouter
from pydantic import BaseModel, Field


router = APIRouter(prefix="/summarise", tags=["summarise"])


class SummariseRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=10000)
    max_bullets: int = Field(default=5, ge=1, le=10)


class SummariseResponse(BaseModel):
    summary: list[str]
    total_bullets: int


@router.post("", response_model=SummariseResponse)
def summarise(request: SummariseRequest):

    # Simple placeholder summarisation
    sentences = [
        sentence.strip()
        for sentence in request.text.split(".")
        if sentence.strip()
    ]

    bullets = [
        sentence + "."
        for sentence in sentences[:request.max_bullets]
    ]

    return SummariseResponse(
        summary=bullets,
        total_bullets=len(bullets)
    )
