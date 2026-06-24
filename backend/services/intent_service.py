def detect_intent(
    message: str
):

    message = message.lower()

    api_keywords = [
        "generate api",
        "apis",
        "endpoint",
        "rest api"
    ]

    for keyword in api_keywords:
        if keyword in message:
            return "api_generation"

    return "chat"