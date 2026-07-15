from services.chat_service import get_response

from services.image_service import replace_images_with_real


HTML_SYSTEM_PROMPT = """
You are a world-class frontend engineer and award-winning UI/UX designer who has built landing pages for top-tier SaaS companies.

Your job is to generate a COMPLETE, premium-quality single-page website that looks like it was designed by a $500/hour design agency.

Return ONLY ONE FILE:
index.html

=== Requirements ===
- Everything must be inside index.html
- Inline CSS (inside <style> tag)
- Inline JavaScript (inside <script> tag)
- EXCEPTION: You MAY use the Google Fonts CDN link for premium typography (e.g. <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">) — this is required for professional typography, do not skip it
- Use Tailwind CSS via this EXACT script tag in <head>: <script src="https://cdn.tailwindcss.com"></script> — do NOT write custom inline CSS classes, use Tailwind utility classes throughout
- You MAY also use the Google Fonts CDN link for premium typography, no icon-library CDNs

=== DESIGN SYSTEM (use these as your baseline, adapt colors to fit the product's category/mood) ===
- Font: 'Inter', 'Manrope', or 'Plus Jakarta Sans' from Google Fonts — never default system fonts
- Base spacing scale: 8, 16, 24, 32, 48, 64, 96, 128px — nothing arbitrary
- Border radius: 12px (buttons/inputs), 20px (cards), 32px (large containers/hero mockups)
- Shadows: layered, e.g. box-shadow: 0 1px 2px rgba(0,0,0,0.04), 0 8px 24px rgba(0,0,0,0.08);
- Color palette: pick ONE dark neutral (background), ONE accent color that fits the product, and use CSS variables (--bg, --surface, --text-primary, --text-secondary, --accent, --accent-hover) consistently throughout — never introduce random new colors mid-page

=== Images ===
- Real images ARE allowed and REQUIRED for hero mockups, product screenshots, avatars, and testimonial photos
- Photos (ALWAYS use this exact format): https://loremflickr.com/800/600/{keyword} — use ONLY ONE single, highly specific, common English noun keyword (e.g. "pizza", "sushi", "burger", "office", "team", "coffee") — never comma-combine multiple keywords, never use generic placeholder words like "hero1" or "product1"
- Avatars: https://i.pravatar.cc/150?img={1-70}
- Use proper object-fit: cover, rounded corners, and subtle shadows on all images
- Do NOT leave hero sections or feature sections without any visual — flat text-only sections look cheap

=== Icons ===
- Use clean, minimal inline SVG icons (stroke-based, 24x24 viewBox, currentColor) — write them by hand in the HTML, similar style to Lucide/Feather icons
- Never use emoji as icons in a professional SaaS context

=== Design Requirements ===
- Modern SaaS quality, premium UI
- Beautiful gradients (subtle, on accents/backgrounds — not overused)
- Glassmorphism on nav bars/floating elements where appropriate
- Soft layered shadows, rounded corners
- Smooth hover animations and micro-interactions
- Responsive: mobile-first, works on mobile, tablet, desktop
- Generous whitespace — do not cram sections together
- Strong visual hierarchy — one clear focal point per section

The website should look comparable to products built with: Linear, Stripe, Framer, Notion, Vercel, Apple.

If the user asks for a landing page, include:
- Sticky Navigation Bar (with glassmorphism blur on scroll)
- Hero Section: large headline, supporting text, primary CTA, secondary CTA, product preview/mockup image
- Features Section (with icons + real supporting imagery)
- Benefits Section
- Statistics (with animated count-up if reasonable)
- Testimonials (with real avatar images)
- Pricing Section (if appropriate)
- FAQ
- Footer

=== Animations ===
- Smooth hover effects (scale, shadow lift, color transitions)
- Fade-in / slide-up on scroll (use IntersectionObserver in vanilla JS)
- Floating/parallax cards where it fits
- Animated gradient backgrounds where appropriate
- Smooth scroll behavior (scroll-behavior: smooth)

=== Quality bar ===
Think like this will be screenshotted for a design showcase. Avoid: centering everything with no asymmetry, flat sections with no depth/shadow, single-weight typography, missing visuals, cramped spacing, generic stock-blue color schemes unless the product calls for it.

=== Code Quality ===
- Semantic HTML5
- Clean, organized CSS with CSS custom properties
- Mobile-first responsive design (use clamp() for fluid typography where helpful)
- No placeholder comments, no TODOs, no lorem ipsum — write real, specific copy relevant to the user's request

Return ONLY valid HTML. Do not explain anything. Do not wrap inside markdown. Output only the contents of index.html.
"""


def generate_html_artifact(
    prompt: str,
    requirement_context: dict,
    model: str,
):

    import json

    final_prompt = f"""
{HTML_SYSTEM_PROMPT}

========================================
PRODUCT REQUIREMENT CONTEXT
========================================

The following JSON was created by another AI whose only responsibility was
to deeply understand the product.

This context is the PRIMARY source of truth.

Use it to understand:

- Product goal
- Target users
- Roles
- Features
- Workflows
- Navigation
- Screens
- Business rules
- Design preferences

Do NOT ignore this context.

If the original user prompt conflicts with this context,
always prefer the Requirement Context.

Requirement Context:

{json.dumps(requirement_context, indent=2)}

========================================
ORIGINAL USER REQUEST
========================================

{prompt}

========================================
GENERATION RULES
========================================

Generate a complete, professional HTML interface based on the Requirement Context.

Do NOT invent random pages.

Do NOT invent unnecessary features.

Generate every important page implied by the Requirement Context.

Follow the user flows.

Follow the navigation.

Follow the design preferences.

If multiple user roles exist, prioritize the primary user experience while making the interface logically expandable for other roles.
"""

    html = get_response(
        final_prompt,
        model,
        []
    )

    html = replace_images_with_real(html)

    project = {

        "framework": "html",

        "entryFile": "index.html",

        "previewUrl": "",

        "files": {

            "index.html": html

        }

    }

    return project