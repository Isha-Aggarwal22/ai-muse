from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from routers.chat_router import router as chat_router
from sqlalchemy.orm import Session
from fastapi import Depends
from database.dependencies import get_db
from services.conversation_service import (
    handle_conversation
)
from routers.artifact_router import (
    router as artifact_router
)
from routers.preview_router import router as preview_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    
)

app.include_router(chat_router)
app.include_router(artifact_router)
app.include_router(preview_router)

class ChatRequest(BaseModel):
    chat_id: int
    message: str
    model: str


@app.get("/")
def home():
    return {"message": "FastAPI is working!"}


@app.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):

    response = handle_conversation(
        chat_id=request.chat_id,
        message=request.message,
        model=request.model,
        db=db
    )

    return {
        "response": response
    }