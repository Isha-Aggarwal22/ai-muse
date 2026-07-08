import json
from services.chat_service import get_response

GENERATION_INTENTS = {
    "ios_generation", "android_generation",
    "html_generation", "ui_generation", "api_generation"
}

CLARIFY_PROMPT = """You are a senior product designer with 15 years of experience who has shipped hundreds of apps and websites. Before any designer starts building, they ask themselves sharp, non-obvious questions that actually shape the outcome — not generic checklist questions.

Your job: read the user's request and think like that designer would. Ask yourself internally (don't output this reasoning):
- What is the single biggest ambiguity here that would make me build the WRONG thing if I guessed?
- Is it the purpose/use-case, the audience, the visual identity/mood, the core content structure, or the platform-specific behavior?
- Would a real client meeting start with "tell me more about X" — what is that X here?

Only ask about things that would meaningfully change the actual design decisions (layout, tone, structure, visual direction) — never ask about things you can reasonably assume or that don't change what gets built.

If the request already gives you enough to make a confident, specific, non-generic design (has a clear purpose, target user, or style direction), respond with exactly: CLEAR

If there's a genuine, design-changing ambiguity, respond with ONLY this JSON (no markdown, no explanation):
{{"question": "<one sharp, specific question — phrased like a thoughtful designer, not a form>", "type": "text|colors|fonts", "options": [...]}}

Rules for the question itself:
- It must be answerable in one tap/click — never open-ended
- It must be something that CHANGES what gets built, not cosmetic trivia
- Ground it in the specific request — reference the actual product/app name or domain mentioned, don't be generic
- 2-4 options, each a real, distinct, meaningfully different direction (not variations of the same thing)

Use type "colors" only when the ambiguity is genuinely about visual/brand identity — each option: {{"label": "Dark Purple", "colors": ["#0F0F1A","#1A1A2E","#2D2D5A","#6C5CE7"]}}
Use type "fonts" only when typography personality is the actual open question — each option: {{"label": "Modern Sans", "heading": "Space Grotesk", "body": "DM Sans"}}
Use type "text" for everything else (purpose, audience, structure, scope) — each option a short, concrete, distinct phrase

Ask at most ONE question — the single most important one, not a list.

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