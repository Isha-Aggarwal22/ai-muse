from sqlalchemy import (
    Column,
    Integer,
    String,
    JSON,
    ForeignKey,
    DateTime
)

from sqlalchemy.sql import func

from database.database import Base


class Artifact(Base):
    __tablename__ = "artifacts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    chat_id = Column(
        Integer,
        ForeignKey(
            "chats.id",
            ondelete="CASCADE"
        ),
        nullable=False
    )
    message_id = Column(
    Integer,
    ForeignKey(
        "messages.id",
        ondelete="CASCADE"
    ),
    nullable=False
)

    type = Column(
        String,
        nullable=False
    )

    title = Column(
        String,
        nullable=False
    )

    content = Column(
        JSON,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )