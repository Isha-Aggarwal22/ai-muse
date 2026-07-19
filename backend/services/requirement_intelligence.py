import json

from prompts.requirement_intelligence_prompt import (
    REQUIREMENT_INTELLIGENCE_PROMPT,
)
import logging
logger = logging.getLogger(__name__)
from schemas.requirement_schema import REQUIREMENT_CONTEXT
from services.ai_service import ai_service

def analyze_requirements(
    message: str,
    model: str,
    context=None,
):

    try:

        response = ai_service.generate(
        model=model,
        message=message,
        context=context,
        system_prompt=REQUIREMENT_INTELLIGENCE_PROMPT,
    )

        logger.debug("Requirement intelligence response received")

        if isinstance(response, dict):
            response = response.get("response", "")
        response = (
            response.replace("```json", "")
                    .replace("```", "")
                    .strip()
        )

        start = response.find("{")
        end = response.rfind("}")

        # JSON mila
        if start != -1 and end != -1:
            try:
                response = response[start:end + 1]
                return json.loads(response)
            except json.JSONDecodeError:
                logger.exception("Invalid JSON returned by LLM")

        # JSON nahi mila -> Normal Chat
        logger.warning("Requirement intelligence returned non-JSON response")

        return {
            "intent": "chat",
            "clarification_required": False,
        }

    except Exception as e:

        logger.error(response)

        return REQUIREMENT_CONTEXT.copy()