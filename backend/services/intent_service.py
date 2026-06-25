def detect_intent(message: str):

    message = message.lower()

    api_keywords = [
        "generate api",
        "apis",
        "endpoint",
        "rest api"
    ]

    ui_keywords = [
        "ui",
        "homepage",
        "landing page",
        "dashboard",
        "website",
        "screen"
    ]

    for keyword in api_keywords:
        if keyword in message:
            return "api_generation"

    for keyword in ui_keywords:
        if keyword in message:
            return "ui_generation"

    return "chat"