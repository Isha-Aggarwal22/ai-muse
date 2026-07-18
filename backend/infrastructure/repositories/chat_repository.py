from sqlalchemy.orm import Session
from models.chat import Chat


class ChatRepository:

    @staticmethod
    def get_chat(db: Session, chat_id: int):
        return (
            db.query(Chat)
            .filter(Chat.id == chat_id)
            .first()
        )

    @staticmethod
    def create_chat(db: Session, chat: Chat):
        db.add(chat)
        db.commit()
        db.refresh(chat)
        return chat

    @staticmethod
    def save(db: Session, chat: Chat):
        db.add(chat)
        db.commit()
        db.refresh(chat)
        return chat