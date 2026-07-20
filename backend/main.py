from fastapi import FastAPI, Depends
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func as sqlfunc
from routers.document_router import router as document_router
from database.dependencies import get_db
from models.message import Message

from services.conversation.conversation_service import handle_conversation

from routers.chat_router import router as chat_router
from routers.artifact_router import router as artifact_router
from routers.preview_router import router as preview_router
from routers.auth_router import router as auth_router

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(artifact_router)
app.include_router(preview_router)
app.include_router(document_router)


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
    db: Session = Depends(get_db),
):
    data = handle_conversation(
        chat_id=request.chat_id,
        message=request.message,
        model=request.model,
        db=db,
    )

    return data


@app.get("/chats/{chat_id}/tokens")
def get_token_usage(
    chat_id: int,
    db: Session = Depends(get_db),
):
    total = (
        db.query(sqlfunc.sum(Message.token_count))
        .filter(Message.chat_id == chat_id)
        .scalar()
        or 0
    )

    return {
        "total_tokens": total,
        "estimated_cost": round(total * 0.000002, 4),
    }

from sqlalchemy import text
from database.database import engine

@app.get("/debug-db")
def debug_db():
    with engine.connect() as conn:
        db_name = conn.execute(text("SELECT current_database()")).scalar()
        tables = conn.execute(text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema='public'
        """)).fetchall()

    return {
        "database": db_name,
        "tables": [t[0] for t in tables]
    }