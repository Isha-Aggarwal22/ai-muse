def detect_intent(message: str):

    message = message.lower()

    api_keywords = [
        "generate api",
        "apis",
        "endpoint",
        "rest api",
    ]

    html_keywords = [
        "landing page",
        "homepage",
        "portfolio",
        "marketing website",
        "website",
        "restaurant website",
        "company website",
        "startup website",
        "event website",
        "personal website",
    ]

    react_keywords = [
        "react",
        "dashboard",
        "component",
        "admin panel",
        "ui",
        "screen",
        "next.js",
        "typescript",
        "tailwind",
    ]

    android_keywords = [
        "android app",
        "android screen",
        "android ui",
        "mobile app",
        "kotlin",
        "jetpack compose",
        "android activity",
        "mobile screen",
        "android layout",
    ]

    for keyword in api_keywords:
        if keyword in message:
            return "api_generation"

    for keyword in html_keywords:
        if keyword in message:
            return "html_generation"

    for keyword in android_keywords:
        if keyword in message:
            return "android_generation"

    for keyword in react_keywords:
        if keyword in message:
            return "ui_generation"

    return "chat"