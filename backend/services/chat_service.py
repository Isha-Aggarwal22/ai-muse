def get_response(model: str):

    if model == "openai":
        return "OpenAI selected"

    elif model == "gemini":
        return "Gemini selected"

    elif model == "claude":
        return "Claude selected"

    return "Unknown model"