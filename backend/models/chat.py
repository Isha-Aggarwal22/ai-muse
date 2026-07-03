from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func

from database.database import Base


class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    model = Column(String, nullable=False)

    pending_intent = Column(String, nullable=True)
    pending_message = Column(Text, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )