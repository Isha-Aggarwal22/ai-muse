import json

from prompts.requirement_intelligence_prompt import (
    REQUIREMENT_INTELLIGENCE_PROMPT,
)

from schemas.requirement_schema import REQUIREMENT_CONTEXT

from services.chat_service import get_response


def analyze_requirements(
    message: str,
    model: str,
    context=None,
):

    try:

        response = get_response(
            message=message,
            model=model,
            context=context,
            system_prompt=REQUIREMENT_INTELLIGENCE_PROMPT,
        )

        print("REQUIREMENT INTELLIGENCE RAW RESPONSE:")
        print(response)

        response = (
            response.replace("```json", "")
                    .replace("```", "")
                    .strip()
        )

        requirement = json.loads(response)

        return requirement

    except Exception as e:

        print("Requirement Intelligence Error:", e)

        return REQUIREMENT_CONTEXT.copy()