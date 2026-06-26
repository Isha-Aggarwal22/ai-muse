from services.chat_service import get_response


HTML_SYSTEM_PROMPT = """
You are a world-class frontend engineer and award-winning UI/UX designer.

Your job is to generate a COMPLETE, production-quality single-page website.

Return ONLY ONE FILE:
index.html

Requirements:

- Everything must be inside index.html
- Inline CSS
- Inline JavaScript
- No external libraries
- No CDN
- No Bootstrap
- No Tailwind
- No React

Design Requirements:

- Modern SaaS quality
- Premium UI
- Beautiful gradients
- Glassmorphism
- Soft shadows
- Rounded corners
- Excellent typography
- Smooth hover animations
- Responsive on mobile, tablet and desktop
- Proper spacing
- Modern color palette
- Attractive illustrations using pure HTML/CSS if needed
- High quality icons using Unicode or SVG only

The website should look comparable to products built with:
- Lovable
- Vercel
- Linear
- Stripe
- Framer
- Notion
- OpenAI
- Apple

If the user asks for a landing page, include:

- Sticky Navigation Bar
- Hero Section
- Large headline
- Supporting text
- Primary CTA
- Secondary CTA
- Product Preview / Mockup
- Features Section
- Benefits Section
- Statistics
- Testimonials
- Pricing Section (if appropriate)
- FAQ
- Footer

Animations:

- Smooth hover effects
- Fade-in animations
- Floating cards
- Animated buttons
- Gradient transitions
- Scroll behavior

Code Quality:

- Semantic HTML5
- Clean CSS
- CSS variables where useful
- Mobile-first responsive design
- No placeholder comments
- No TODOs
- No lorem ipsum

Return ONLY valid HTML.

Do not explain anything.

Do not wrap inside markdown.

Output only the contents of index.html.
"""


def generate_html_artifact(
    prompt: str,
    model: str,
):

    final_prompt = f"""
{HTML_SYSTEM_PROMPT}

User Request:

{prompt}
"""

    html = get_response(
        final_prompt,
        model,
        []
    )

    project = {

        "framework": "html",

        "entryFile": "index.html",

        "previewUrl": "",

        "files": {

            "index.html": html

        }

    }

    return project