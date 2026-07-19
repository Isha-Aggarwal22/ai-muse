from services.llm.llm_router import llm_router


DEFAULT_SYSTEM_PROMPT = (
    "You are an expert developer and designer. "
    "Generate exactly what is requested without unnecessary explanation."
)


def get_response(
    message: str,
    model: str,
    context: list = None,
    system_prompt: str = None,
):

    response = llm_router.generate(
        model=model,
        message=message,
        context=context,
        system_prompt=system_prompt,
    )

    if isinstance(response, dict):
        return response.get("text", "")

    return response


def get_response_raw(
    message: str,
    model: str,
    context: list = None,
):
    return get_response(
        message=message,
        model=model,
        context=context,
        system_prompt=DEFAULT_SYSTEM_PROMPT,
    )