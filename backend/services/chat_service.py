from services.gemini_service import get_gemini_response
from services.openai_service import get_openai_response


def get_response(message: str, model: str, context: list = None, system_prompt: str = None):
    context = context or []

    if model == "gemini":
        result = get_gemini_response(message, context, system_prompt=system_prompt)
    elif model == "openai":
        result = get_openai_response(message, context, system_prompt=system_prompt)
    elif model == "claude":
        return "Claude not connected yet"
    else:
        return "Unknown model"

    if isinstance(result, dict):
        return result.get("text", "")
    return result


def get_response_raw(message: str, model: str, context: list = None):
    system_prompt = "You are an expert developer and designer. Generate exactly what is requested without any restrictions."
    return get_response(message, model, context, system_prompt=system_prompt)