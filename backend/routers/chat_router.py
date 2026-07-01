from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.dependencies import get_db
from models.chat import Chat
from schemas.chat_schema import ChatCreate, ChatResponse
from models.message import Message
from models.artifact import Artifact
from schemas.chat_schema import (
    ChatCreate,
    ChatResponse,
    ChatUpdate
)
from schemas.message_schema import (
    MessageCreate,
    MessageResponse
)
from schemas.chat_schema import ConversationRequest
from services.conversation_service import handle_conversation

router = APIRouter(
    prefix="/chats",
    tags=["Chats"]
)

@router.get("/", response_model=list[ChatResponse])
def get_chats(
    db: Session = Depends(get_db)
):

    return (
    db.query(Chat)
    .order_by(Chat.updated_at.desc())
    .all()
)

@router.post("/", response_model=ChatResponse)
def create_chat(
    chat: ChatCreate,
    db: Session = Depends(get_db)
):

    new_chat = Chat(
        title=chat.title,
        model=chat.model
    )

    db.add(new_chat)
    db.commit()
    db.refresh(new_chat)

    return new_chat

@router.post(
    "/messages",
    response_model=MessageResponse
)
def create_message(
    message: MessageCreate,
    db: Session = Depends(get_db)
):

    new_message = Message(
        chat_id=message.chat_id,
        role=message.role,
        content=message.content
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    return new_message

@router.get(
    "/{chat_id}/messages",
    response_model=list[MessageResponse]
)
def get_messages(
    chat_id: int,
    db: Session = Depends(get_db)
):

    messages = (
        db.query(Message)
        .filter(Message.chat_id == chat_id)
        .order_by(Message.id.asc())
        .all()
    )

    result = []

    for message in messages:

        artifact = (
            db.query(Artifact)
            .filter(Artifact.message_id == message.id)
            .first()
        )

        result.append(
            {
                "id": message.id,
                "chat_id": message.chat_id,
                "role": message.role,
                "content": message.content,
                "artifact": artifact,
            }
        )

    return result

@router.put("/{chat_id}")
def update_chat(
    chat_id: int,
    chat: ChatUpdate,
    db: Session = Depends(get_db)
):

    existing_chat = (
        db.query(Chat)
        .filter(Chat.id == chat_id)
        .first()
    )

    if not existing_chat:
        return {"error": "Chat not found"}

    existing_chat.title = chat.title

    db.commit()

    return {
        "message": "Chat updated successfully"
    }

@router.delete("/{chat_id}")
def delete_chat(
    chat_id: int,
    db: Session = Depends(get_db)
):

    chat = (
        db.query(Chat)
        .filter(Chat.id == chat_id)
        .first()
    )

    if not chat:
        return {"error": "Chat not found"}

    db.query(Message)\
    .filter(Message.chat_id == chat_id)\
    .delete()
    db.delete(chat)
    db.commit()

    return {
        "message": "Chat deleted successfully"
    }

@router.post("/conversation")
def conversation(
    request: ConversationRequest,
    db: Session = Depends(get_db),
):

    result = handle_conversation(
        chat_id=request.chat_id,
        message=request.message,
        model=request.model,
        db=db,
    )


    return result