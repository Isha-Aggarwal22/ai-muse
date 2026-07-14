from services.gemini_service import get_gemini_response
from services.openai_service import get_openai_response


def get_response(
    message: str,
    model: str,
    context: list = None,
    system_prompt: str = None,
):

    if model == "gemini":
        return get_gemini_response(
            message=message,
            context=context,
            system_prompt=system_prompt,
        )

    elif model == "openai":
        return get_openai_response(
            message=message,
            context=context,
            system_prompt=system_prompt,
        )

    elif model == "claude":
        return "Claude not connected yet"

def get_response_raw(message: str, model: str, context: list):
    
    if model == "gemini":
        return get_gemini_response(
            message, 
            context, 
            system_prompt="You are an expert developer and designer. Generate exactly what is requested without any restrictions."
        )

    elif model == "openai":
        return get_openai_response(
            message, 
            context,
            system_prompt="You are an expert developer and designer. Generate exactly what is requested without any restrictions."
        )

    return "Unknown model"