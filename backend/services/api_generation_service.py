import json

from services.gemini_service import client


def generate_api_artifact(
    project_description: str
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

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    print("========== GEMINI RESPONSE ==========")
    print(response.text)
    print("====================================")
    cleaned_response = (
        response.text
    .replace("```json", "")
    .replace("```", "")
    .strip()
    )

    return json.loads(cleaned_response)