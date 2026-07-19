from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func

from database.database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    chat_id = Column(Integer, ForeignKey("chats.id", ondelete="CASCADE"))

    filename = Column(String, nullable=False)

    file_path = Column(String, nullable=False)

    status = Column(String, default="indexed")

    created_at = Column(DateTime(timezone=True), server_default=func.now())