from sqlalchemy.orm import Session

from models.message import Message
from models.chat import Chat

import json
from services.title_service import generate_chat_title
from services.context_service import get_chat_context
from services.chat_service import get_response
from services.artifact_service import save_artifact
from services.generation_dispatcher import dispatch_generation
from services.requirement_orchestrator import (
    build_requirement_context,
)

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

    if chat and chat.title == "New Chat":
        chat.title = generate_chat_title(message, model)
        db.commit()

    # Load Context
    context = get_chat_context(
        db,
        chat_id,
    )

    # User is answering a previous clarification
    if chat.pending_message and chat.pending_intent:

        previous_analysis = json.loads(chat.pending_intent)
        print(previous_analysis)
        message = f"""
            Original Request:
            {chat.pending_message}

            User Clarification:
            {message}
            """

        chat.pending_message = None
        chat.pending_intent = None
        db.commit()
        context = get_chat_context(
        db,
        chat_id,
    )

    try:
        analysis = build_requirement_context(
            message=message,
            model=model,
            context=context,
        )
    except Exception as e:
        print("Analyzer Error:", e)

        response = "⚠️ The selected AI model is currently unavailable. Please try again in a moment or switch to another model."

        assistant_message = Message(
            chat_id=chat_id,
            role="assistant",
            content=json.dumps(response),
        )

        db.add(assistant_message)
        db.commit()

        return {
            "response": response,
            "artifact": None,
            "title": chat.title,
        }

    print("REQUEST ANALYSIS:", analysis)

    if analysis["clarification_required"]:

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
            content=content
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

    if analysis["intent"] == "generation":

        try:
            generation = dispatch_generation(
                analysis=analysis,
                message=message,
                model=model,
                requirement_context=analysis,
            )
        except Exception as e:
            print("Generation Error:", e)

            response = "⚠️ The selected AI model is currently unavailable. Please try again in a moment or switch to another model."

            assistant_message = Message(
                chat_id=chat_id,
                role="assistant",
                content=json.dumps(response),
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
            response = get_response(
                message,
                model,
                context,
            )
        except Exception as e:
            print("Chat Error:", e)
            response = "⚠️ The selected AI model is currently unavailable. Please try again in a moment or switch to another model."

            assistant_message = Message(
                chat_id=chat_id,
                role="assistant",
                content=json.dumps(response),
            )

            db.add(assistant_message)
            db.commit()
            response = (
                "⚠️ The selected AI model is currently unavailable. "
                "Please try again later."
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

        artifact_title = generate_chat_title(
            message,
            model,
        )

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

    return {"response": response, "artifact": artifact_data, "title": chat.title}