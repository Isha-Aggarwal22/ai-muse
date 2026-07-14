import json

from services.chat_service import get_response


def generate_api_artifact(
    project_description: str,
    requirement_context: dict,
    model: str
):

    prompt = f"""
Generate REST APIs for this project.

Project:
{project_description}

Return ONLY valid JSON.

Format:

{{
  "type": "api_design",
  "title": "Project APIs",
  "apis": [
    {{
      "name": "Login",
      "method": "POST",
      "path": "/auth/login"
    }}
  ]
}}
"""

    response = get_response(
        prompt,
        model,
        []
    )

    print("========== MODEL RESPONSE ==========")
    print(response)
    print("===================================")

    cleaned_response = (
        response
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    return json.loads(cleaned_response)