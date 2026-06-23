import os
from google import genai
from dotenv import load_dotenv

from app.config.system_prompt import AI_MUSE_SYSTEM_PROMPT

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def get_gemini_response(message: str , context: list):

    conversation_history = ""   
    for item in context:

        conversation_history += (
        f"{item['role']}: "
        f"{item['content']}\n"
    )
    final_prompt = f"""
{AI_MUSE_SYSTEM_PROMPT}
Conversation History:

{conversation_history}

Current User Query: 
{message}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=final_prompt
    )

    return response.text