
from fastapi import APIRouter
from pydantic import BaseModel, Field


router = APIRouter(prefix="/quiz", tags=["quiz"])


class QuizRequest(BaseModel):
    topic: str = Field(..., min_length=1, max_length=100)
    num_questions: int = Field(default=5, ge=1, le=20)


class QuizResponse(BaseModel):
    topic: str
    num_questions: int
    questions: list[str]


@router.post("", response_model=QuizResponse)
def create_quiz(request: QuizRequest):

    questions = [
        f"Question {i + 1} about {request.topic}?"
        for i in range(request.num_questions)
    ]

    return QuizResponse(
        topic=request.topic,
        num_questions=request.num_questions,
        questions=questions
    )
