from services.chat_service import get_response


UI_SYSTEM_PROMPT = """
You are a senior frontend engineer.

Generate ONLY the App.tsx component.

Requirements:

- React
- TypeScript
- Tailwind CSS

Rules:

- Do NOT use external libraries.
- Do NOT use framer-motion.
- Do NOT use shadcn/ui.
- Do NOT use Radix UI.
- Do NOT use react-icons.
- Do NOT import anything except React.

- Export default App.
- No explanations.
- No markdown.
- No ```tsx.
- Return only valid TSX.
"""


def generate_ui_artifact(
    prompt: str,
    model: str
):

    final_prompt = f"""
{UI_SYSTEM_PROMPT}

User Request:
{prompt}
"""

    response = get_response(
    final_prompt,
    model,
    []
)

    project = {

    "framework": "react",

    "entryFile": "src/App.tsx",

    "previewUrl": "",

    "files": {

        "package.json": """
{
  "name": "generated-app",
  "private": true,
  "version": "1.0.0",
  "scripts": {
    "dev": "vite"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.0.0",
    "vite": "^5.0.0"
  }
}
""",

        "src/main.tsx": """
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'

ReactDOM.createRoot(
document.getElementById('root')!
).render(
<React.StrictMode>
<App />
</React.StrictMode>
)
""",

        "src/index.css": "",

        "src/App.tsx": response
    }
}

    return project