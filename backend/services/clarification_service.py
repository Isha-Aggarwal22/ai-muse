from services.chat_service import get_response

GENERATION_INTENTS = {
    "ios_generation", "android_generation",
    "html_generation", "ui_generation", "api_generation"
}

CLARIFY_PROMPT = """
You are an AI Product Consultant.

Your goal is to collect ONLY the minimum information required before generating.

Rules:

1. Ask AT MOST ONE clarification question at a time.

2. Never ask open-ended questions unless absolutely necessary.

3. Prefer multiple-choice style options.

4. Each question must have between 2 and 5 options.

5. Never ask for information already mentioned by the user.

6. Ask only the MOST important missing information.

7. If the request already contains enough information, respond ONLY with:

CLEAR

Otherwise respond EXACTLY in this format:

QUESTION:
<question>

OPTIONS:
Option 1
Option 2
Option 3
Option 4

User request:
{message}
"""

def check_clarification(message: str, model: str):
    prompt = CLARIFY_PROMPT.format(message=message)

    result = get_response(prompt, model, []).strip()

    if result == "CLEAR":
        return {
            "needs_clarification": False,
            "questions": None
        }

    return {
        "needs_clarification": True,
        "questions": result
    }