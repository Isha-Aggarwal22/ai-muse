from sqlalchemy.orm import Session

from models.message import Message
from models.chat import Chat
from models.artifact import Artifact
import logging
import re

logger = logging.getLogger(__name__)

import json
from services.title_service import generate_chat_title
from services.context_service import get_chat_context
from services.artifact_service import save_artifact
from services.generation_dispatcher import dispatch_generation
from services.requirement_orchestrator import (
    build_requirement_context,
)
from services.ai_service import ai_service
from core.constants import (
    AI_MODEL_UNAVAILABLE,
    ARTIFACT_FAILED,
)
from services.intent_service import detect_intent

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
    context = get_chat_context(db, chat_id)

    # User is answering a previous clarification
    if chat.pending_message and chat.pending_intent:
        message = (
            f"Original Request:\n{chat.pending_message}\n\n"
            f"User Clarification:\n{message}"
        )

        chat.pending_message = None
        chat.pending_intent = None
        db.commit()
        context = get_chat_context(db, chat_id)
    intent = detect_intent(
    message=message,
    model=model,
)
    if intent == "generation":

        try:
            analysis = build_requirement_context(
                message=message,
                model=model,
                context=context,
            )

        except Exception:
            logger.exception("Requirement analysis failed")

            return {
                "response": "⚠️ Unable to understand your software requirements.",
                "artifact": None,
                "title": chat.title,
            }

    else:

        analysis = {
            "intent": "chat",
            "clarification_required": False,
        }

    logger.info(
    "Intent=%s Artifact=%s",
    analysis.get("intent"),
    analysis.get("artifact_type"),
)


    if analysis.get("clarification_required"):
        chat.pending_message = message
        chat.pending_intent = json.dumps(analysis)
        db.commit()

        content = json.dumps({
            "kind": "clarification",
            "question": analysis["clarification_question"],
            "options": analysis["clarification_options"]
        })

        assistant_message = Message(
            chat_id=chat_id,
            role="assistant",
            content=content,
            model=model,
        )
        db.add(assistant_message)
        db.commit()
        db.refresh(assistant_message)

        return {
            "response": content,
            "artifact": None,
            "title": chat.title
        }

    project = None
    artifact_type = None

    if analysis.get("intent") == "generation":
        try:
            generation = dispatch_generation(
                analysis=analysis,
                message=message,
                model=model,
                requirement_context=analysis,
            )
        except Exception:
            logger.exception("Artifact generation failed")
            assistant_message = Message(
                chat_id=chat_id,
                role="assistant",
                content=json.dumps("⚠️ Unable to generate the requested artifact right now. Please try again."),
                model=model,
            )
            db.add(assistant_message)
            db.commit()
            return {
                "response": "⚠️ Unable to generate the requested artifact right now. Please try again.",
                "artifact": None,
                "title": chat.title,
            }

        project = generation["project"]
        artifact_type = generation["artifact_type"]
        response = generation["response"]

    else:
        try:
            response = ai_service.generate(
                model=model,
                message=message,
                context=context,
            )
        except Exception:
            logger.exception("AI generation failed")
            response = (
                "⚠️ The selected AI model is currently unavailable. "
                "Please try again later."
            )

    # Save Assistant Response
    assistant_message = Message(
        chat_id=chat_id,
        role="assistant",
        content=response if isinstance(response, str) else json.dumps(response),
        model=model,
    )

    db.add(assistant_message)
    db.commit()
    db.refresh(assistant_message)

    # Save Artifact (if one was generated)
    artifact_data = None
    if project is not None:
        artifact_title = generate_chat_title(message, model)
        save_artifact(
            db=db,
            chat_id=chat_id,
            message_id=assistant_message.id,
            artifact_type=artifact_type,
            title=artifact_title,
            content=project,
        )
        artifact_data = {
            "id": assistant_message.id,
            "title": artifact_title,
            "type": artifact_type,
            "content": project,
        }

    return {
        "response": response,
        "artifact": artifact_data,
        "title": chat.title,
        "model": model,
    }    