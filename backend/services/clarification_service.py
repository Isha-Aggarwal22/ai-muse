import json
from services.chat_service import get_response

GENERATION_INTENTS = {
    "ios_generation", "android_generation",
    "html_generation", "ui_generation", "api_generation"
}

CLARIFY_PROMPT = """Decide if this request needs clarification to build a great result.

If specific enough, respond: CLEAR

If vague, respond with ONLY this JSON (no markdown):
{{"question": "<short question>", "type": "text|colors|fonts", "options": [...]}}

For type "colors": each option is {{"label": "Dark Purple", "colors": ["#0F0F1A","#1A1A2E","#2D2D5A","#6C5CE7"]}}
For type "fonts": each option is {{"label": "Modern Sans", "heading": "Space Grotesk", "body": "DM Sans"}}
For type "text": each option is a plain string

Max 2 questions total across the conversation, 2-4 options each.

User request: {message}
"""

def check_clarification(message: str, model: str):
    prompt = CLARIFY_PROMPT.format(message=message)
    result = get_response(prompt, model, []).strip()

    if result.startswith("CLEAR"):
        return {"needs_clarification": False, "data": None}

    try:
        clean = result
        if "```json" in clean:
            clean = clean.split("```json", 1)[1]
        elif clean.startswith("```"):
            clean = clean[3:]
        if clean.strip().endswith("```"):
            clean = clean.rsplit("```", 1)[0]
        data = json.loads(clean.strip())
        return {"needs_clarification": True, "data": data}
    except Exception as e:
        print("CLARIFICATION PARSE ERROR:", e)
        return {"needs_clarification": False, "data": None}