from google import genai
import os

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_chat_title(
    first_message: str
):

    prompt = f"""
Generate a concise chat title.

Rules:
- Maximum 5 words
- No quotes
- Professional
- Return only title

User Message:
{first_message}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()