
from fastapi import FastAPI
from datetime import datetime, timezone

from app.routers import chat, quiz, summarise


app = FastAPI(
    title="Backend API",
    description="Beginner-friendly FastAPI backend with AI endpoints.",
    version="1.0.0"
)


app.include_router(chat.router)
app.include_router(quiz.router)
app.include_router(summarise.router)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": app.version,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "message": "API is running"
    }
