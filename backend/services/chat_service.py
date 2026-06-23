#ans based on model(redirect)

from services.gemini_service import get_gemini_response
from services.openai_service import get_openai_response

def get_response(message: str, model: str , context: list):

    if model == "gemini":
        return get_gemini_response(message,context)

    elif model == "openai":
        return get_openai_response(message,context)

    elif model == "claude":
        return "Claude not connected yet"

    return "Unknown model"