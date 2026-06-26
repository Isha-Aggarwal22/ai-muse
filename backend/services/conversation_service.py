from sqlalchemy.orm import Session

from models.message import Message
from models.chat import Chat

import json

from services.context_service import get_chat_context
from services.chat_service import get_response
from services.intent_service import detect_intent
from services.api_generation_service import generate_api_artifact
from services.ui_generation_service import generate_ui_artifact
from services.html_generation_service import generate_html_artifact
from services.artifact_service import save_artifact


def handle_conversation(
    chat_id: int,
    message: str,
    model: str,
    db: Session,
):

    # Save User Message
    user_message = Message(
        chat_id=chat_id,
        role="user",
        content=message,
    )

    db.add(user_message)
    db.commit()

    # Load Chat
    chat = (
        db.query(Chat)
        .filter(Chat.id == chat_id)
        .first()
    )

    # Load Context
    context = get_chat_context(
        db,
        chat_id,
    )

    # Detect Intent
    intent = detect_intent(message)

    if intent == "api_generation":

        project = generate_api_artifact(
            message,
            model,
        )

        save_artifact(
            db=db,
            chat_id=chat_id,
            artifact_type="api_design",
            title="Generated API Design",
            content=project,
        )

        response = (
            "✅ API generated successfully.\n\n"
            "Open the artifact from the sidebar."
        )

    elif intent == "ui_generation":

        project = generate_ui_artifact(
            message,
            model,
        )

        save_artifact(
            db=db,
            chat_id=chat_id,
            artifact_type="ui_design",
            title=message,
            content=project,
        )

        response = (
            "✅ React UI generated successfully.\n\n"
            "Open the artifact from the sidebar to preview."
        )

    elif intent == "html_generation":

        project = generate_html_artifact(
            message,
            model,
        )

        save_artifact(
            db=db,
            chat_id=chat_id,
            artifact_type="html_design",
            title=message,
            content=project,
        )

        response = (
            "✅ HTML website generated successfully.\n\n"
            "Open the artifact from the sidebar to preview."
        )

    else:

        response = get_response(
            message,
            model,
            context,
        )

    # Save Assistant Response
    assistant_message = Message(
        chat_id=chat_id,
        role="assistant",
        content=json.dumps(response),
    )

    db.add(assistant_message)
    db.commit()

    return response