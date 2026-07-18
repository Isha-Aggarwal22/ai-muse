import os
from google import genai
from dotenv import load_dotenv
from app.config.system_prompt import AI_MUSE_SYSTEM_PROMPT

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_gemini_response(message: str, context: list = None, system_prompt: str = None):
    conversation_history = ""
    context = context or []

    for item in context:
        conversation_history += f"{item['role']}: {item['content']}\n"

    active_system_prompt = system_prompt if system_prompt else AI_MUSE_SYSTEM_PROMPT

    final_prompt = f"""
{active_system_prompt}

Conversation History:
{conversation_history}

Current User Query:
{message}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=final_prompt,
        config={
            "max_output_tokens": 65536,
            "temperature": 0.7
        }
    )

    token_count = 0
    if response.usage_metadata:
        token_count = response.usage_metadata.total_token_count or 0

    return {
        "text": response.text,
        "token_count": token_count
    }