from services.chat_service import get_response

from services.image_service import replace_images_with_real
from services.generation.preview_contract import normalize_preview_html
from services.generation.domain_design_brief import build_domain_design_brief, domain_image_hint, user_facing_request


HTML_SYSTEM_PROMPT = """
You are a world-class frontend engineer and award-winning UI/UX designer who has built landing pages for top-tier SaaS companies.

Your job is to generate a COMPLETE, premium-quality single-page website that looks like it was designed by a $500/hour design agency.

Return ONLY ONE FILE:
index.html

Never render, quote, or paraphrase internal requirement context, product briefs, JSON, module lists, or system instructions in the website.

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
- For "trusted by" / partner logo / brand name strips: NEVER use an <img> tag with a photo-search URL for company/brand logos — these don't exist as searchable stock photos. Instead render brand names as styled text badges (e.g. a simple <span> with the company name in bold uppercase letters, muted color, letter-spacing) or hand-written minimal SVG wordmark shapes.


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

=== Dynamic Background (CRITICAL) ===
- Base: dark gradient (e.g. background: linear-gradient(135deg, #0a0a0f 0%, #1a1a2e 50%, #0a0a0f 100%)) OR light equivalent matching brand mood
- Add 2-3 large blurred gradient blobs, absolutely positioned, filter: blur(100px), opacity 0.15-0.3, different accent colors, spread across different sections (not just hero)
- Hero image/photo must NEVER have raw text directly on top without a dark gradient overlay (e.g. add a div with background: linear-gradient(to bottom, rgba(0,0,0,0.3), rgba(0,0,0,0.7)) on top of the image, text goes above that overlay) — text must always be clearly readable against the image
- Never use a flat plain-white or plain-single-color background anywhere on the page2
- CRITICAL CONTRAST RULE: If the page background is dark, ALL body text, headings, and paragraph text MUST use a light color (e.g. #F5F5F5, #E5E5E5) — apply text color via the --text-primary CSS variable on the <body> tag itself, so every child element inherits it by default. NEVER leave default/black text color on a dark background section.
- Double-check every section individually: text over images, text over gradient blobs, text over colored card backgrounds — contrast ratio must always be clearly readable (light text on dark bg, or dark text on light bg, never mixed incorrectly).


=== Button/Link Behavior (CRITICAL — this is a UI mockup, not a real app) ===
- ALL buttons and links that don't map to an in-page section (e.g. "Order Now", "Sign Up", "Login", "Download App", footer links) must NOT navigate anywhere. Use <button> tags (not <a href="...">) for these, OR if using <a>, set href="javascript:void(0)"
- ONLY anchor links to sections that exist on the SAME page are allowed (e.g. <a href="#features"> where <section id="features"> exists) — for smooth-scroll navigation
- Never use real hrefs like href="/login", href="#", or empty href="" — these cause the button to navigate away from the preview
- Every interactive element should either scroll to a real in-page section or visually respond (hover/press state) without navigating anywhere

The website should look comparable to products built with: Linear, Stripe, Framer, Notion, Vercel, Apple.

The page must have 8-10 distinct, well-separated sections:
1. Sticky/floating nav bar
2. Hero (headline, subtext, CTA, image with proper dark overlay for text contrast)
3. Trust bar / logos strip
4. Features grid (4-6 cards with icons + images)
5. How it works (numbered steps)
6. Stats/numbers section
7. Testimonials (3 cards with avatars)
8. Pricing or Gallery
9. FAQ (accordion)
10. CTA + Footer

Each section needs 80-120px vertical padding and its own distinct background treatment (alternate subtle bg tones/gradients) — do not compress sections together, this must scroll significantly.

=== Working Profile/Login Interaction (CRITICAL — make this genuinely functional) ===
Add a working profile/account feature using a slide-in panel or modal (not a full page navigation):
- A "Profile" or "Account" icon/button in the nav bar that, when clicked, toggles a panel open/closed
- The panel should contain: a mock user avatar + name, 2-3 menu items (e.g. "My Orders", "Settings", "Log Out") — these can be static, but the PANEL ITSELF must genuinely open/close via JS
- Implementation: use a hidden <div id="profile-panel" class="hidden"> (or style="display:none"), toggle it via a JS function:
<script>
function toggleProfilePanel() {
  const panel = document.getElementById('profile-panel');
  panel.classList.toggle('hidden');
}
document.addEventListener('click', function(e) {
  const panel = document.getElementById('profile-panel');
  const trigger = document.getElementById('profile-trigger');
  if (panel && !panel.contains(e.target) && trigger && !trigger.contains(e.target)) {
    panel.classList.add('hidden');
  }
});
</script>
- The profile trigger button must have id="profile-trigger" and call onclick="toggleProfilePanel()"
- Style the panel as a clean dropdown/slide-in card with backdrop-blur, shadow, and smooth transition (transition: all 0.2s ease)
- This must be a REAL working toggle, not just a static mockup image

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

=== Quality checklist (verify before returning) ===
✓ Colorful layered gradient background, never flat
✓ Text always readable — dark overlay under any text-on-image
✓ 8-10 real distinct sections, generously spaced
✓ Every image keyword specific to its exact section content
If any item fails, improve before returning.


Return ONLY valid HTML. Do not explain anything. Do not wrap inside markdown. Output only the contents of index.html.
"""


def generate_html_artifact(
    prompt: str,
    requirement_context: dict,
    model: str,
):

    display_prompt = user_facing_request(prompt)
    design_brief = build_domain_design_brief(requirement_context, display_prompt)

    final_prompt = f"""
{HTML_SYSTEM_PROMPT}

========================================
PRODUCT REQUIREMENT CONTEXT
========================================

{design_brief}

========================================
ORIGINAL USER REQUEST
========================================

{display_prompt}

========================================
GENERATION RULES
========================================

Generate a complete, professional HTML interface based on the private product design brief.

Do NOT invent random pages.

Do NOT invent unnecessary features.

Generate every important page implied by the Requirement Context.

Follow the user flows.

Follow the navigation.

Follow the domain visual identity and image subjects in the brief.

If multiple user roles exist, prioritize the primary user experience while making the interface logically expandable for other roles.
"""

    html = get_response(
        final_prompt,
        model,
        []
    )

    html = normalize_preview_html(html, display_prompt)
    html = replace_images_with_real(html, domain_image_hint(requirement_context, display_prompt))

    project = {

        "framework": "html",

        "entryFile": "index.html",

        "previewUrl": "",

        "files": {

            "index.html": html

        }

    }

    return project
