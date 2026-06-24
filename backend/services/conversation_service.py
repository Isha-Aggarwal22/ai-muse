from sqlalchemy.orm import Session

from models.message import Message
from models.chat import Chat

from services.context_service import get_chat_context
from services.chat_service import get_response
from services.title_service import generate_chat_title
from services.intent_service import detect_intent
from services.api_generation_service import generate_api_artifact


def handle_conversation(
    chat_id: int,
    message: str,
    model: str,
    db: Session
):

    # Save User Message
    user_message = Message(
        chat_id=chat_id,
        role="user",
        content=message
    )

    db.add(user_message)
    db.commit()

    # Generate title for new chat
    chat = (
        db.query(Chat)
        .filter(Chat.id == chat_id)
        .first()
    )

    if chat and chat.title == "New Chat":

        generated_title = generate_chat_title(
            message
        )

        chat.title = generated_title

        db.commit()

    # Load Context
    context = get_chat_context(
        db,
        chat_id
    )

    # Detect Intent
    intent = detect_intent(message)

    if intent == "api_generation":

        response = generate_api_artifact(
            message
        )

    else:

        response = get_response(
            message,
            model,
            context
        )

    # Save Assistant Response
    assistant_message = Message(
        chat_id=chat_id,
        role="assistant",
        content=str(response)
    )

    db.add(assistant_message)
    db.commit()

    return response