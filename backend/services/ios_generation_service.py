from services.chat_service import get_response
import json

IOS_SYSTEM_PROMPT = """
You are a world-class iOS engineer who specializes in modern,
production-quality apps built with Swift and SwiftUI.

Your job is to generate a COMPLETE, production-quality single iOS screen.

Return ONLY a JSON object with exactly 2 keys:
{
  "swift": "<full ContentView.swift content here>",
  "preview": "<full HTML file with Tailwind CSS that visually matches the iOS UI>"
}

Swift Requirements:
- Use Swift only
- Use SwiftUI for the entire UI
- No UIKit
- Use @State for local UI state
- Use VStack, HStack, ZStack, List, ScrollView where appropriate
- SF Symbols for icons

Design Requirements:
- Clean, modern iOS style
- Proper padding and spacing
- Rounded corners, proper shadows
- Clear visual hierarchy

Preview HTML requirements:
- Use Tailwind CSS via CDN
- Match the same UI layout, colors, and components
- iOS style — rounded corners, proper shadows, light/dark colors
- Fully self-contained single HTML file
- Add this CSS in <style> tag: * { box-sizing: border-box; max-width: 100%; } body { overflow-x: hidden; scrollbar-width: none; -ms-overflow-style: none; } body::-webkit-scrollbar { display: none; } ::-webkit-scrollbar { display: none; }
- Do NOT use <img> tags anywhere — use emojis or CSS/Unicode icons instead
- Do NOT use any external image URLs
- No explanation, no markdown, just the JSON object
"""


def generate_ios_artifact(
    prompt: str,
    model: str,
):

    final_prompt = f"""
{IOS_SYSTEM_PROMPT}

User Request:

{prompt}
"""

    raw = get_response(final_prompt, model, [])

    try:
        clean = raw.strip()
        if "```json" in clean:
            clean = clean.split("```json", 1)[1]
        elif clean.startswith("```"):
            clean = clean[3:]
        if clean.strip().endswith("```"):
            clean = clean.rsplit("```", 1)[0]
        parsed = json.loads(clean.strip())
        swift_code = parsed.get("swift", "")
        preview_html = parsed.get("preview", "")
    except Exception as e:
        print("JSON PARSE ERROR:", e)
        swift_code = raw
        preview_html = ""

    project = {
        "framework": "ios",
        "language": "swift",
        "entryFile": "ContentView.swift",
        "previewUrl": "",
        "files": {
            "ContentView.swift": swift_code,
            "preview.html": preview_html,
        }
    }

    return project