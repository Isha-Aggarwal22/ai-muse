from sqlalchemy.orm import Session

from models.message import Message
from models.chat import Chat

import json

from services.title_service import generate_chat_title
from models.artifact import Artifact
from services.ios_generation_service import generate_ios_artifact

from services.clarification_service import check_clarification, GENERATION_INTENTS

from services.context_service import get_chat_context
from services.chat_service import get_response
from services.intent_service import detect_intent
from services.api_generation_service import generate_api_artifact
from services.ui_generation_service import generate_ui_artifact
from services.html_generation_service import generate_html_artifact
from services.android_generation_service import generate_android_artifact
from services.artifact_service import save_artifact


def handle_conversation(
    chat_id: int,
    message: str,
    model: str,
    db: Session,
):
    # Load Chat PEHLE karo, user message save karne se pehle
    chat = (
        db.query(Chat)
        .filter(Chat.id == chat_id)
        .first()
    )

    if not chat:
        return {"response": "Chat not found", "artifact": None, "title": ""}

    # Ab user message save karo
    user_message = Message(
        chat_id=chat_id,
        role="user",
        content=message,
    )
    db.add(user_message)
    db.commit()

    if chat and chat.title == "New Chat":
        chat.title = generate_chat_title(message, model)
        db.commit()

    # Load Context
    context = get_chat_context(
        db,
        chat_id,
    )

    # Detect Intent
    intent = detect_intent(message)

    clarity = {
    "needs_clarification": False,
    "questions": None
    }

    if intent == "generic_generation" and not chat.pending_intent:
        chat.pending_intent = "generic_generation"
        chat.pending_message = message
        db.commit()
        content = json.dumps({
            "kind": "clarification",
            "question": "Which platform is this for?",
            "type": "text",
            "options": ["iOS App", "Android App", "Website / Web App"]
        })
        assistant_message = Message(chat_id=chat_id, role="assistant", content=content)
        db.add(assistant_message)
        db.commit()
        db.refresh(assistant_message)
        return {"response": content, "artifact": None, "title": chat.title}

    if chat.pending_intent == "generic_generation":
        combined = f"{chat.pending_message}. Platform: {message}"
        intent = detect_intent(combined)
        message = combined
        chat.pending_intent = None
        chat.pending_message = None
        db.commit()
        clarity = check_clarification(message, model) if intent in GENERATION_INTENTS else {"needs_clarification": False, "data": None}

    elif chat.pending_intent:
        message = f"{chat.pending_message}\n\nAdditional details: {message}"
        intent = chat.pending_intent
        chat.pending_intent = None
        chat.pending_message = None
        db.commit()

        regeneration_keywords = [
            "do the same", "same for", "convert to", "make it",
            "now make", "also make", "for android", "for ios",
            "for web", "as android", "as ios", "as website",
            "do the same for android", "do the same for ios",
            "do the same for web"
        ]

        is_regeneration = any(kw in message.lower() for kw in regeneration_keywords)

        if is_regeneration:
            last_artifact = db.query(Artifact).filter(
                Artifact.chat_id == chat_id
            ).order_by(Artifact.id.desc()).first()

            if last_artifact and isinstance(last_artifact.content, dict):
                prev_content = last_artifact.content
                files = prev_content.get("files", {})
                first_file = list(files.values())[0][:500] if files else ""
                message = f"{message}. Recreate this exact same app/design but for the requested platform. Previous project code reference: {first_file}"

        elif intent in GENERATION_INTENTS:
            clarity = check_clarification(message, model)


    if clarity["needs_clarification"]:
        chat.pending_intent = intent
        chat.pending_message = message
        db.commit()
        content = json.dumps({"kind": "clarification", **clarity["data"]})
        assistant_message = Message(chat_id=chat_id, role="assistant", content=content)
        db.add(assistant_message)
        db.commit()
        db.refresh(assistant_message)
        return {"response": content, "artifact": None, "title": chat.title}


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

    elif intent == "ios_generation":

        project = generate_ios_artifact(
            message,
            model,
        )

        response = (
            "✅ iOS app generated successfully.\n\n"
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
    artifact_data = None
    if project is not None:
        artifact_type_map = {
            "api_generation": "api_design",
            "ui_generation": "ui_design",
            "html_generation": "html_design",
            "android_generation": "android_design",
            "ios_generation": "ios_design",
        }
        artifact_title = generate_chat_title(message, model)
        save_artifact(
            db=db,
            chat_id=chat_id,
            message_id=assistant_message.id,
            artifact_type=artifact_type_map[intent],
            title=artifact_title,
            content=project,
        )
        artifact_data = {
            "id": assistant_message.id,
            "title": artifact_title,
            "type": artifact_type_map[intent],
            "content": project,
        }

    return {"response": response, "artifact": artifact_data, "title": chat.title}