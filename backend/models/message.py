from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.sql import func

from database.database import Base


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    chat_id = Column(
        Integer,
        ForeignKey("chats.id", ondelete="CASCADE"),
        nullable=False
    )

    role = Column(String, nullable=False)

    content = Column(Text, nullable=False)
    model = Column(String, nullable=True)
    token_count = Column(Integer, default=0, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )