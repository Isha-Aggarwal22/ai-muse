from services.chat_service import get_response


def generate_chat_title(message: str, model: str) -> str:
    try:
        prompt = f"""Generate a short chat title (maximum 5 words). Only return the title.
User Message: {message}"""
        title = get_response(prompt, model, [])
        return title.strip().replace('"', "")
    except Exception as e:
        print("TITLE GEN FAILED:", e)
        return message[:50] + ("..." if len(message) > 50 else "")