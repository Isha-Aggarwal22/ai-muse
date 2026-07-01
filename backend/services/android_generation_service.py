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

Return ONLY a JSON object with exactly 2 keys:
{
  "kotlin": "<full MainActivity.kt content here>",
  "preview": "<full HTML file with Tailwind CSS that visually matches the Android UI>"
}

Preview HTML requirements:
- - Add this CSS in <style> tag: * { box-sizing: border-box; max-width: 100%; } body { overflow-x: hidden; scrollbar-width: none; -ms-overflow-style: none; } body::-webkit-scrollbar { display: none; } ::-webkit-scrollbar { display: none; }
- Do NOT use <img> tags anywhere — use emojis or CSS/Unicode icons instead
- Do NOT use any external image URLs
- Use Tailwind CSS via CDN
- Match the same UI layout, colors, and components
- Material3 style — rounded corners, proper shadows, dark/light colors
- Fully self-contained single HTML file
- No explanation, no markdown, just the JSON object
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

    import json
    raw = get_response(final_prompt, model, [])
    try:
        clean = raw.strip()
        # Remove ```json or ``` from start
        if "```json" in clean:
            clean = clean.split("```json", 1)[1]
        elif clean.startswith("```"):
            clean = clean[3:]
        # Remove ``` from end
        if clean.strip().endswith("```"):
            clean = clean.rsplit("```", 1)[0]
        parsed = json.loads(clean.strip())
        kotlin_code = parsed.get("kotlin", "")
        preview_html = parsed.get("preview", "")
    except Exception as e:
        print("JSON PARSE ERROR:", e)
        kotlin_code = raw
        preview_html = ""
    project = {

        "framework": "android",

        "language": "kotlin",

        "entryFile": "MainActivity.kt",

        "previewUrl": "",

        "files": {
            "MainActivity.kt": kotlin_code,
            "preview.html": preview_html,
        }

    }

    return project