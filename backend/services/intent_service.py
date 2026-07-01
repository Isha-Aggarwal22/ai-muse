def detect_intent(message: str):
    message = message.lower().strip()

    generation_words = [
        "create",
        "generate",
        "build",
        "design",
        "make",
        "develop",
    ]

    # User must actually be asking to generate something
    wants_generation = any(
        word in message for word in generation_words
    )

    if not wants_generation:
        return "chat"

    api_keywords = [
        "api",
        "endpoint",
        "rest api",
    ]

    html_keywords = [
        "website",
        "landing page",
        "portfolio",
        "homepage",
    ]

    react_keywords = [
        "react",
        "dashboard",
        "admin panel",
        "ui",
        "component",
        "next.js",
    ]

    android_keywords = [
        "android",
        "jetpack compose",
        "kotlin",
        "mobile app",
    ]

    if any(keyword in message for keyword in api_keywords):
        return "api_generation"

    if any(keyword in message for keyword in android_keywords):
        return "android_generation"

    if any(keyword in message for keyword in html_keywords):
        return "html_generation"

    if any(keyword in message for keyword in react_keywords):
        return "ui_generation"

    return "chat"