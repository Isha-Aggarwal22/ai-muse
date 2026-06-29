from sqlalchemy.orm import Session
from sqlalchemy.sql import func

from models.chat import Chat
from models.message import Message

import json

from services.context_service import get_chat_context
from services.chat_service import get_response
from services.intent_service import detect_intent
from services.api_generation_service import generate_api_artifact
from services.ui_generation_service import generate_ui_artifact
from services.html_generation_service import generate_html_artifact
from services.artifact_service import save_artifact
from services.title_service import generate_chat_title


def handle_conversation(
    chat_id: int,
    message: str,
    model: str,
    db: Session,
):

    # ------------------------------------
    # Save User Message
    # ------------------------------------

    user_message = Message(
        chat_id=chat_id,
        role="user",
        content=message,
    )

    db.add(user_message)
    db.commit()
    # ------------------------------------
    # Load Chat
    # ------------------------------------

    chat = (
        db.query(Chat)
        .filter(Chat.id == chat_id)
        .first()
    )
    # -----------------------------
# Update Last Activity
# -----------------------------
    chat.updated_at = func.now()
    db.commit()

    # ------------------------------------
    # Generate Chat Title
    # ------------------------------------

    if chat.title == "New Chat":

        chat.title = generate_chat_title(
            message,
            model,
        )

        db.commit()

    # ------------------------------------
    # Load Context
    # ------------------------------------

    context = get_chat_context(
        db,
        chat_id,
    )

    # ------------------------------------
    # Detect Intent
    # ------------------------------------

    intent = detect_intent(message)

    project = None
    artifact = None
    artifact_type = None
    artifact_title = None

    # ------------------------------------
    # API Generation
    # ------------------------------------

    if intent == "api_generation":

        project = generate_api_artifact(
            message,
            model,
        )

        artifact_type = "api_design"
        artifact_title = message

        response = (
            "✅ API generated successfully.\n\n"
            "Open the artifact from the chat or workspace."
        )

    # ------------------------------------
    # UI Generation
    # ------------------------------------

    elif intent == "ui_generation":

        project = generate_ui_artifact(
            message,
            model,
        )

        artifact_type = "ui_design"
        artifact_title = message

        response = (
            "✅ React UI generated successfully.\n\n"
            "Open the artifact from the chat or workspace."
        )

    # ------------------------------------
    # HTML Generation
    # ------------------------------------

    elif intent == "html_generation":

        project = generate_html_artifact(
            message,
            model,
        )

        artifact_type = "html_design"
        artifact_title = message

        response = (
            "✅ HTML website generated successfully.\n\n"
            "Open the artifact from the chat or workspace."
        )

    # ------------------------------------
    # Normal Conversation
    # ------------------------------------

    else:

        response = get_response(
            message,
            model,
            context,
        )

    # ------------------------------------
    # Save Assistant Message
    # ------------------------------------

    assistant_message = Message(
        chat_id=chat_id,
        role="assistant",
        content=json.dumps(response),
    )

    db.add(assistant_message)
    db.commit()
    db.refresh(assistant_message)

    # ------------------------------------
    # Save Artifact
    # ------------------------------------

    if project is not None:

        artifact = save_artifact(
            db=db,
            chat_id=chat_id,
            message_id=assistant_message.id,
            artifact_type=artifact_type,
            title=artifact_title,
            content=project,
        )

    # ------------------------------------
    # Response
    # ------------------------------------

    return {
        "response": response,
        "title": chat.title,
        "artifact": (
            {
                "id": artifact.id,
                "message_id": artifact.message_id,
                "title": artifact.title,
                "type": artifact.type,
                "content": artifact.content,
            }
            if artifact
            else None
        ),
    }