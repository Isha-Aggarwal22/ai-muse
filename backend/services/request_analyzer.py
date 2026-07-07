import json

from services.chat_service import get_response

REQUEST_ANALYZER_PROMPT = """
You are AI-MUSE's Request Analyzer.

Your ONLY responsibility is to understand the user's request.

Do NOT answer the user.
Do NOT generate code.
Do NOT explain anything.

Return ONLY valid JSON.

The intent can only be:

- chat
- generation

If the intent is generation, determine:

- artifact_type
    - ui
    - api

- technology
    - react
    - html
    - android
    - ios
    - null

- platform
    - web
    - mobile
    - backend
    - null

Only ask a clarification question if generation CANNOT reasonably begin.

Always assume sensible defaults.

Examples:

"Build Spotify using React"

→ No clarification.

"Build Android Notes App"

→ No clarification.

"Generate REST API"

→ No clarification.

"Build Spotify"

→ Clarification required because platform is unknown.

Return JSON exactly like this:

{
    "intent":"generation",

    "artifact_type":"ui",

    "technology":"react",

    "platform":"web",

    "clarification_required":false,

    "missing_information":null,

    "clarification_question":"",

    "clarification_options":[],

    "confidence":0.98
}

Return ONLY JSON.
"""


def analyze_request(
    message: str,
    model: str,
    context=None,
):
    response = get_response(
    message=message,
    model=model,
    context=context,
    system_prompt=REQUEST_ANALYZER_PROMPT,
)

    print("ANALYZER RAW RESPONSE:")
    print(response)

    try:
        response = response.strip()

        response = (
            response.replace("```json", "")
                    .replace("```", "")
                    .strip()
        )

        return json.loads(response)

    except Exception as e:
        print("Analyzer JSON Error:", e)

        return {
            "intent": "chat",

            "artifact_type": None,

            "technology": None,

            "platform": None,

            "clarification_required": False,

            "missing_information": None,

            "clarification_question": "",

            "clarification_options": [],

            "confidence": 0.0,
}