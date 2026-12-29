
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field


router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    answer: str
    model: str
    tokens_used: int


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):

    clean_message = request.message.strip()

    if not clean_message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    # Placeholder response (no external AI call)
    return ChatResponse(
        answer=f"You asked: {clean_message}",
        model="placeholder",
        tokens_used=0
    )
