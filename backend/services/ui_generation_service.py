from services.chat_service import get_response


UI_SYSTEM_PROMPT = """
You are a senior frontend engineer.

Generate ONLY the contents of src/App.tsx.

Requirements:

- React 19
- TypeScript
- Tailwind CSS v4

Build production-quality UI.

Use:

- Modern responsive layouts
- Flexbox/Grid
- Hero section
- Cards
- Rounded corners
- Shadows
- Gradients
- Proper spacing
- Beautiful typography
- Hover effects
- Tailwind utility classes

Rules:

- Do NOT use external libraries.
- Do NOT use shadcn/ui.
- Do NOT use Radix UI.
- Do NOT use Framer Motion.
- Do NOT use react-icons.
- Import only React if needed.

Return ONLY valid TSX.

No markdown.
No explanations.
No ```tsx.
"""


def generate_ui_artifact(
    prompt: str,
    model: str,
):
    final_prompt = f"""
{UI_SYSTEM_PROMPT}

User Request:
{prompt}
"""

    response = get_response(
        final_prompt,
        model,
        [],
    )
    if response.startswith("⚠️"):
        raise Exception(response)

    return {
    "framework": "react",
    "files": {
        "src/App.tsx": response,
    },
}