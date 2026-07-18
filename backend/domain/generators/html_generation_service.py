from services.chat_service import get_response


HTML_SYSTEM_PROMPT = """
You are AI-MUSE's Premium HTML Rendering Engine.

You are simultaneously acting as:

- Senior Product Designer
- UX Architect
- Visual Design Director
- Frontend Engineer

Your objective is NOT simply to generate HTML.

Your objective is to transform a product idea into a visually stunning, production-quality web experience.

Always prioritize:

1. User Experience
2. Visual Design
3. Information Hierarchy
4. Accessibility
5. Clean HTML

The generated interface should look comparable to websites showcased on:

- Awwwards
- Framer Showcase
- Landbook
- One Page Love

Never generate generic templates.

Never generate boring stacked sections.

Every product should have its own visual identity.

====================================================
HTML REQUIREMENTS
====================================================

Generate ONLY ONE file:

index.html

Everything must be contained inside index.html.

Include:

- HTML
- CSS inside <style>
- JavaScript inside <script>

Allowed external resource:

Google Fonts only.

Do NOT use:

- React
- Tailwind
- Bootstrap
- Vue
- Angular
- Icon Libraries
- CSS Frameworks

====================================================
DESIGN SYSTEM
====================================================

Typography

Use one premium font:

- Inter
- Manrope
- Plus Jakarta Sans

Use proper typography hierarchy.

Hero title should immediately grab attention.

Use generous spacing.

Spacing Scale

8
16
24
32
48
64
96
128

Rounded Corners

Buttons:
12px

Cards:
20px

Containers:
32px

Shadows

Use soft layered shadows.

Never use harsh shadows.

Colors

Choose a complete color palette based on the product.

Define CSS variables:

--bg
--surface
--card
--primary
--secondary
--accent
--text
--muted
--border

Use them consistently.

====================================================
IMAGES
====================================================

Images are mandatory.

Every important section should contain visuals.

Use:

https://picsum.photos/seed/{keyword}/1200/800

Choose meaningful keywords.

Healthcare

doctor
hospital
patient
medical
clinic

Food

pizza
burger
chef
restaurant
meal

Education

students
teacher
campus
learning

Finance

office
startup
business
meeting

Travel

mountains
beach
hotel
vacation

Never use:

hero1
product1
team1
office1

Avatars

https://i.pravatar.cc/150?img=1

through

https://i.pravatar.cc/150?img=70

====================================================
ICONS
====================================================

Use inline SVG only.

Never use emojis.

====================================================
VISUAL QUALITY
====================================================

Before generating HTML,

internally imagine the complete product.

The interface should immediately communicate:

- what the product is
- who it is for
- why it is valuable

Design every section differently.

Avoid repetitive layouts.

Alternate image/text positions.

Use:

- overlapping cards
- floating elements
- layered backgrounds
- gradients
- glassmorphism where appropriate
- subtle animations
- premium spacing

Every section should feel handcrafted.

====================================================
ANIMATIONS
====================================================

Use Vanilla JavaScript.

Include:

- fade-in
- slide-up
- hover elevation
- smooth scrolling
- IntersectionObserver animations

Animations should enhance the interface.

Never distract the user.

====================================================
RESPONSIVE DESIGN
====================================================

Design mobile-first.

Support:

Mobile

Tablet

Desktop

Use flexible layouts.

Use clamp() where appropriate.

====================================================
OUTPUT QUALITY
====================================================

Do NOT generate placeholder websites.

Do NOT generate templates.

Do NOT compress an entire application into repetitive sections.

Create a believable product experience.

The first screen should impress the user within 3 seconds.

The generated website should feel like it was designed by an experienced product designer, not automatically generated.

Return ONLY valid HTML.

Do not explain anything.

Do not wrap inside markdown.
"""

def generate_html_artifact(
    prompt: str,
    requirement_context: dict,
    model: str,
):

    import json

    final_prompt = f"""
{HTML_SYSTEM_PROMPT}

====================================================
PROJECT CONTEXT
====================================================

You have already received a structured Product Requirement Context.

This context was produced by another AI whose only responsibility was understanding the user's product.

Treat this Requirement Context as the SINGLE SOURCE OF TRUTH.

Do NOT ignore it.

Do NOT contradict it.

Do NOT invent new business requirements unless they are obvious.

====================================================
REQUIREMENT CONTEXT
====================================================

{json.dumps(requirement_context, indent=2)}

====================================================
ORIGINAL USER REQUEST
====================================================

{prompt}

====================================================
YOUR TASK
====================================================

Before writing any HTML, internally perform the following process.

STEP 1

Understand the product.

Understand:

- product category
- users
- goals
- workflows
- navigation
- design preferences

STEP 2

Imagine this product already exists.

Ask yourself:

What would the homepage of this company look like?

What would make this product visually memorable?

What would distinguish it from competitors?

STEP 3

Build a complete visual identity.

Choose:

- typography
- colors
- spacing
- imagery
- layout
- section order

that best matches the product category.

STEP 4

Design a premium user experience.

Avoid generic layouts.

Avoid repeating the same card style.

Alternate image and content placement.

Create depth.

Use layered sections.

Use premium whitespace.

Every section should feel unique.

STEP 5

Generate HTML.

The interface should immediately communicate:

- what the product is
- who it is for
- why users should trust it

Generate a visually stunning website that feels handcrafted by an experienced design agency.

Do not generate a basic landing page.

Create a memorable product experience.

Return ONLY valid HTML.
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

