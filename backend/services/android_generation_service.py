from services.chat_service import get_response


ANDROID_SYSTEM_PROMPT = """
You are a world-class Android engineer who specializes in modern,
production-quality apps built with Kotlin and Jetpack Compose.

Your job is to generate a COMPLETE, production-quality single Android screen.

Return ONLY ONE FILE:
MainActivity.kt

Requirements:

- Use Kotlin only
- Use Jetpack Compose for the entire UI
- Use Material3 components (androidx.compose.material3)
- No XML layouts
- No Fragments
- No View system code
- Use a single Activity (ComponentActivity) as the entry point
- Use remember / mutableStateOf for local UI state
- Use Modifier chains properly for spacing and layout
- Use Column, Row, Box, LazyColumn where appropriate

Design Requirements:

- Clean, modern Material3 look
- Proper padding and spacing (use 8dp/16dp/24dp scale)
- Use MaterialTheme.colorScheme and MaterialTheme.typography
- Rounded corners on cards and buttons
- Clear visual hierarchy (headline, body, actions)
- Responsive to different screen sizes using weight() and fillMaxWidth()

Code Quality:

- Idiomatic, readable Kotlin
- Composables broken into small reusable functions
- No placeholder comments
- No TODOs
- No lorem ipsum text, use realistic sample content

Return ONLY valid Kotlin code.

Do not explain anything.

Do not wrap inside markdown.

Output only the contents of MainActivity.kt.
"""


def generate_android_artifact(
    prompt: str,
    model: str,
):

    final_prompt = f"""
{ANDROID_SYSTEM_PROMPT}

User Request:

{prompt}
"""

    kotlin_code = get_response(
        final_prompt,
        model,
        []
    )

    project = {

        "framework": "android",

        "language": "kotlin",

        "entryFile": "MainActivity.kt",

        "previewUrl": "",

        "files": {

            "MainActivity.kt": kotlin_code

        }

    }

    return project