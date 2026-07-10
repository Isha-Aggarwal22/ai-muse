import json

from services.chat_service import get_response


DESIGN_PLANNER_PROMPT = """
You are AI-MUSE's Design Planning Engine.

You are NOT a UI generator.

You are NOT a frontend developer.

You are NOT a code generator.

Your responsibility is to convert Product Requirements into a complete UI Design Specification.

Think like a Senior UX Architect.

The Requirement Context has already been prepared by another AI.

Do NOT question it.

Your responsibility is to transform that context into a UI Blueprint.

Your Blueprint should determine:

1. Overall application type
2. Information hierarchy
3. Required pages
4. Page purpose
5. Navigation style
6. User journeys
7. Screen flow
8. Primary user experience
9. Layout style
10. Visual direction

Do NOT design components.

Do NOT write HTML.

Do NOT write React.

Do NOT generate code.

Return ONLY valid JSON.

Return JSON in this format:

{
  "application_type": "",
  "primary_platform": "",
  "layout_style": "",
  "navigation": {
      "type": "",
      "items": []
  },
  "pages": [
      {
          "name": "",
          "purpose": "",
          "primary_user": ""
      }
  ],
  "page_flow": [],
  "primary_user_journey": [],
  "visual_direction": {
      "style": "",
      "density": "",
      "branding": ""
  }
}
"""


def build_design_specification(
    requirement_context: dict,
    model: str,
):

    prompt = f"""
Requirement Context

{json.dumps(requirement_context, indent=2)}
"""

    response = get_response(
        message=prompt,
        model=model,
        context=[],
        system_prompt=DESIGN_PLANNER_PROMPT,
    )

    print("DESIGN PLANNER RAW RESPONSE:")
    print(response)

    response = (
        response.replace("```json", "")
                .replace("```", "")
                .strip()
    )

    return json.loads(response)