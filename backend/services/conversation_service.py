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
from services.android_generation_service import generate_android_artifact
from services.artifact_service import save_artifact
from services.title_service import generate_chat_title
from services.preview_service import start_preview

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
    artifact = None

    if chat.title == "New Chat":

        chat.title = generate_chat_title(
        message,
        model,
    )

        db.commit()
    artifact = None

    if chat.title == "New Chat":

        chat.title = generate_chat_title(
        message,
        model,
    )

        db.commit()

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

        response = (
            "✅ API generated successfully.\n\n"
            "Open the artifact from the sidebar."
        )

    elif intent == "ui_generation":

        project = generate_ui_artifact(
            message,
            model,
        )
        if project is None:

            response = (
        "Gemini is temporarily unavailable. "
        "Please try again."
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

        response = (
            "✅ HTML website generated successfully.\n\n"
            "Open the artifact from the sidebar to preview."
        )

    elif intent == "android_generation":

        project = generate_android_artifact(
            message,
            model,
        )

        response = (
            "✅ Android app generated successfully.\n\n"
            "Open the artifact from the sidebar to preview."
        )

    else:

        project = None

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
    db.refresh(assistant_message)

    # Save Artifact (if one was generated), now that we have message_id
    if project is not None:

        preview = start_preview(project)

        project["preview_url"] = preview["preview_url"]

        artifact_type_map = {
            "api_generation": "api_design",
            "ui_generation": "ui_design",
            "html_generation": "html_design",
            "android_generation": "android_design",
        }

        artifact = save_artifact(
            db=db,
            chat_id=chat_id,
            message_id=assistant_message.id,
            artifact_type=artifact_type_map[intent],
            title=message,
            content=project,
        )
    return {
            "response": response,
            "title": chat.title,
            "model": model,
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
