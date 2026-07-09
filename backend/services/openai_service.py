import os
from openai import OpenAI
from dotenv import load_dotenv

from app.config.system_prompt import AI_MUSE_SYSTEM_PROMPT

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def get_openai_response(
    message: str,
    context: list,
    system_prompt: str = None
):
    active_prompt = system_prompt if system_prompt else AI_MUSE_SYSTEM_PROMPT

    messages = [
        {
            "role": "system",
            "content": active_prompt
        }
    ]

    for item in context:
        messages.append(
            {
                "role": item["role"],
                "content": item["content"]
            }
        )

    messages.append(
        {
            "role": "user",
            "content": message
        }
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    return response.choices[0].message.content