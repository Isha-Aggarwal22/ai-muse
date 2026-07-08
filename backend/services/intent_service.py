def detect_intent(message: str):

    message = message.lower()

    api_keywords = [
        "generate api",
        "apis",
        "endpoint",
        "rest api", 
        "for web",
        "same for web",
        "do the same for web",
        "web version",
        "as a website",
        "webpage",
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

    generic_keywords = [
        # Direct app/product words
        "app", "application", "webapp", "web app", "mobile app",
        "website", "web site", "site", "platform", "portal",
        "tool", "system", "product", "software", "solution",
        "service", "program",

        # Common request phrasings
        "build me", "create me", "make me", "design me",
        "i want an app", "i want a website", "i need an app",
        "i need a website", "help me build", "help me create",
        "help me make", "can you build", "can you create",
        "can you make",

        # Domain/purpose based (implies "some kind of app/site")
        "network", "networking", "community", "marketplace",
        "management", "tracker", "tracking", "booking",
        "reservation", "management system", "crm", "portal for",
        "app for", "website for", "platform for", "tool for",
        "system for",

        # Vague feature-first phrasing
        "something that lets", "something where", "a place where",
        "an app that", "a website that", "a system that",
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
        "for android",
        "same for android",
        "do the same for android",
        "convert to android",
        "make it android",
        "android version",
        "android",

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

    ios_keywords = [
        "ios app",
        "iphone app",
        "swift",
        "swiftui",
        "ios screen",
        "iphone screen",
        "apple app",
        "ios ui",
        "for ios",
        "same for ios",
        "do the same for ios",
        "convert to ios",
        "make it ios",
        "ios version",
        "for iphone",
        "ios",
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

    for keyword in ios_keywords:
        if keyword in message:
            return "ios_generation"

    for keyword in react_keywords:
        if keyword in message:
            return "ui_generation"
            
    for keyword in generic_keywords:
        if keyword in message:
            return "generic_generation"

    return "chat"