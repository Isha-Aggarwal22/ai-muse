from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from services.chat_service import get_response
from services.gemini_service import get_gemini_response
from services.openai_service import get_openai_response
from routers.chat_router import router as chat_router
from sqlalchemy.orm import Session
from fastapi import Depends
from models.message import Message

from database.dependencies import get_db
from services.context_service import get_chat_context

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    
)

app.include_router(chat_router)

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

    user_message = Message(
        chat_id=request.chat_id,
        role="user",
        content=request.message
    )

    db.add(user_message)
    db.commit()

    context = get_chat_context(
        db,
        request.chat_id
    )

    response = get_response(
        request.message,
        request.model,
        context
    )

    assistant_message = Message(
        chat_id=request.chat_id,
        role="assistant",
        content=response
    )

    db.add(assistant_message)
    db.commit()

    return {
        "response": response
    }