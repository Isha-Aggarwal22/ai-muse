from services.llm.ai_service import ai_service


INTENT_PROMPT = """
You are an intent classifier.

Your job is ONLY to classify the user's request.

Return EXACTLY one word.

generation
or
chat

Return generation if the user wants to:
- build an application
- create a website
- generate UI
- generate HTML
- generate React
- generate Android
- generate iOS
- build software
- create a dashboard
- create a landing page

Return chat if the user wants:
- explanation
- comparison
- concept
- programming help
- debugging
- code explanation
- learning
- general discussion

Never explain.

Never output JSON.

Never output markdown.

Return exactly one word.
"""


def detect_intent(message: str, model: str) -> str:

    response = ai_service.generate(
        model=model,
        message=message,
        system_prompt=INTENT_PROMPT,
    )

    response = response.strip().lower()

    if response == "generation":
        return "generation"

    return "chat"