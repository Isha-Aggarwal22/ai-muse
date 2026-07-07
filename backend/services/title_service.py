from services.chat_service import get_response


def generate_chat_title(
    message: str,
    model: str,
) -> str:
    prompt = f"""
Generate a short chat title (maximum 5 words).

Only return the title.

User Message:
{message}
"""

    try:
        title = get_response(
            prompt,
            model,
            [],
        )
    except Exception as e:
        print("Title Generation Error:", e)
        return "New Chat"

    return title.strip().replace('"', "")