#read old messages

from sqlalchemy.orm import Session

from models.message import Message


def get_chat_context(
    db: Session,
    chat_id: int
):

    messages = (
        db.query(Message)
        .filter(Message.chat_id == chat_id)
        .order_by(Message.id.asc())
        .all()
    )

    context = []

    for message in messages:

        context.append(
            {
                "role": message.role,
                "content": message.content
            }
        )

    return context