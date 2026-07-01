import os
from google import genai
from dotenv import load_dotenv

from app.config.system_prompt import AI_MUSE_SYSTEM_PROMPT

load_dotenv()


client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
def get_gemini_response(
    message: str,
    context: list = None,
    system_prompt: str = None
):

    conversation_history = ""   
    for item in context:

        conversation_history += (
        f"{item['role']}: "
        f"{item['content']}\n"
    )
    active_system_prompt = (
    system_prompt
    if system_prompt
    else AI_MUSE_SYSTEM_PROMPT
)

    final_prompt = f"""
{active_system_prompt}

Conversation History:

{conversation_history}

Current User Query:
{message}
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=final_prompt,
        )

    except Exception as e:
        print(e)

        return (
            "⚠️ Gemini is temporarily unavailable. "
            "Please try again in a few moments."
        )
    

    return response.text