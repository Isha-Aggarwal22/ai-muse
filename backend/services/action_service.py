def get_suggested_actions(message: str):
    
    message = message.lower()

    if "app" in message or "project" in message:
        return [
            "Generate PRD",
            "Generate Database",
            "Generate APIs",
            "Generate Architecture"
        ]


    if "database" in message:
        return [
            "Generate Schema",
            "Generate ER Diagram",
            "Generate SQL"
        ]

    return [
        "Generate Code",
        "Generate Documentation"
    ]