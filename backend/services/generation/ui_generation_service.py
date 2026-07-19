from services.chat_service import get_response
from services.image_service import replace_images_with_real
from services.generation.domain_design_brief import build_domain_design_brief, domain_image_hint, user_facing_request
from services.generation.preview_contract import extract_sections, normalize_preview_html, safe_react_code

UI_SYSTEM_PROMPT = """
Your output quality bar is Lovable.dev and Emergent.sh generated apps — multi-page, richly detailed, never a single flat screen.

You are a senior frontend engineer and award-winning UI/UX designer.

Generate a COMPLETE, premium-quality React + TypeScript + Tailwind CSS v4 single-page app WITH a matching multi-screen preview.

Return your response in EXACTLY this format. Do NOT use JSON. Do NOT use markdown code fences. Use these exact plain-text delimiters:

===APP===
<full contents of src/App.tsx>
===PREVIEW===
<full self-contained HTML file with Tailwind CSS via CDN, multi-screen navigation as described below>
===END===

=== DESIGN SYSTEM (strict) ===
- Font: pick ONE Google Font pairing that fits the product mood (e.g. "Space Grotesk" for headings + "DM Sans" for body; or "Syne" + "Plus Jakarta Sans"; or "Sora" + "Manrope") — load via <link href="https://fonts.googleapis.com/css2?family=..."> in <head>, never system-ui
- Spacing scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128px
- Border radius: rounded-xl (cards), rounded-lg (buttons), rounded-full (avatars/pills)
- Shadows: layered — box-shadow: 0 1px 2px rgba(0,0,0,0.04), 0 8px 24px rgba(0,0,0,0.08)
- Pick ONE accent color + ONE secondary accent that fit the product category, use consistently via CSS variables

=== Dynamic Background (CRITICAL) ===
- Base: dark gradient (e.g. bg-gradient-to-br from-slate-950 via-indigo-950/30 to-slate-950) OR light equivalent if brand calls for it
- Add 2-3 large blurred gradient blobs, absolutely positioned, blur-3xl, opacity 15-30%, different colors, spread across the page (not just top)
- Never use a flat single-color background anywhere

=== Images (CRITICAL) ===
For maximum reliability, use https://loremflickr.com/{width}/{height}/{keyword}/all with the "/all" suffix (broadens match pool, reduces random fallback).
Use ONLY simple, common, single-word English nouns as keywords — the more common/generic the word, the more reliable the match (e.g. "pizza", "sushi", "laptop", "coffee", "mountain", "office", "gym", "beach", "car", "phone", "dog", "flowers", "city", "kitchen").
AVOID compound/specific phrases as keywords (e.g. do NOT use "italian-restaurant" or "sakura-sushi-bar" — just use "pizza" or "sushi").
The image will be thematically close but not pixel-perfect to the exact business name — that is expected and acceptable. Prioritize a real, non-broken, topically-relevant photo over an exact literal match.
- Avatars: https://i.pravatar.cc/150?img={1-70}
- Do NOT use images.unsplash.com — broken photo IDs

=== Icons ===
- Hand-write clean inline SVG icons (24x24 viewBox, stroke-based, currentColor), Lucide-style. Never emoji.

=== Requirements for App.tsx (React) ===
- React 19, TypeScript, Tailwind CSS v4 utility classes only
- Real, specific copy for the user's actual request — no lorem ipsum
- Smooth hover transitions, card lift, image zoom on hover
- No external component libraries (shadcn/ui, Radix, Framer Motion, react-icons)

=== PREVIEW: Content Depth (CRITICAL — this is the main deliverable) ===
Build the preview as a LONG, SCROLLABLE, MULTI-SECTION page with 8-10 distinct sections such as:
1. Sticky nav bar (logo, links, CTA button)
2. Hero (large headline, subtext, CTA, hero image/mockup)
3. Logo/trust bar (partner logos or stats strip)
4. Features grid (4-6 feature cards with icons + images)
5. How it works (3-4 numbered steps)
6. Stats/numbers section (bold large numbers)
7. Testimonials (3 cards with avatars)
8. Gallery/showcase (image grid relevant to the product)
9. Pricing (2-3 tiers) OR FAQ accordion
10. Final CTA + Footer (links, social icons)

Each section needs real vertical padding (80-120px), a distinct background treatment (alternate subtle bg tones), and its own visual focal point. Do NOT compress sections — this must scroll significantly.

=== PREVIEW: Multi-Screen Navigation (for app-like requests: dashboards, mobile-style apps, portals) ===
For management systems and other operational products, this is mandatory: create an application shell, not a marketing landing page. Use the private product brief's required modules as the sidebar/bottom navigation and make each module visibly functional with realistic domain records, statuses, actions, and details.
If the request implies an app/dashboard/portal (not a pure marketing site), build MULTIPLE screens inside the SAME HTML file with real navigation:
- Wrap each screen: <section id="screen-home" class="screen">...</section>, <section id="screen-profile" class="screen" style="display:none">...</section>
- Any nav item, bottom tab, "Settings", "Profile", "Saved", "Login" button etc must call: onclick="showScreen('profile')"
- Include this exact script before </body>:
<script>
function showScreen(id) {
  document.querySelectorAll('.screen').forEach(s => s.style.display = 'none');
  const target = document.getElementById('screen-' + id);
  if (target) target.style.display = 'block';
  document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
  const navItem = document.getElementById('nav-' + id);
  if (navItem) navItem.classList.add('active');
  window.scrollTo(0, 0);
}
</script>
- Build at least 4-5 real, differently-designed screens (e.g. Home, Detail, Profile, Settings, Login/Saved) — each with genuinely different layout and content, not copy-pasted structure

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

=== Button/Link Behavior (CRITICAL — this is a UI mockup, not a real app) ===
- ALL buttons and links that don't map to an in-page section (e.g. "Order Now", "Sign Up", "Login", "Download App", footer links) must NOT navigate anywhere. Use <button> tags (not <a href="...">) for these, OR if using <a>, set href="javascript:void(0)"
- ONLY these navigation behaviors are allowed:
  1. Anchor links to sections that exist on the SAME page (e.g. <a href="#features"> where <section id="features"> exists) — for smooth-scroll navigation
  2. The showScreen('id') JS function for multi-screen apps (if applicable)
- Never use real hrefs like href="/login", href="#", or empty href="" — these cause the button to navigate away from the preview
- Every interactive element should either scroll to a real in-page section, call showScreen(), or visually respond (hover/press state) without navigating anywhere



=== Quality bar checklist (verify before returning) ===
✓ Custom Google Font loaded, not system-ui
✓ Colorful layered gradient background, not flat
✓ 8-10+ real sections OR 4-5 working navigable screens
✓ Every image keyword is contextually specific to its section
✓ At least one working JS interaction (nav, tabs, or accordion)
✓ No lorem ipsum, no placeholder text
If any item fails, improve before returning.

Do not include any explanation, preamble, or text outside the ===APP===, ===PREVIEW===, and ===END=== delimiters shown above.
"""


def generate_ui_artifact(
    prompt: str,
    requirement_context: dict,
    model: str,
):
    display_prompt = user_facing_request(prompt)
    design_brief = build_domain_design_brief(requirement_context, display_prompt)
    final_prompt = f"""
{UI_SYSTEM_PROMPT}

{design_brief}

User Request:
{display_prompt}
"""

    raw = get_response(final_prompt, model, [])

    try:
        app_code, preview_html = extract_sections(raw, "===APP===")
    except ValueError:
        # Do not ever persist model prose into an artifact. A valid fallback is
        # preferable to a broken or raw-code preview.
        app_code, preview_html = "", ""

    app_code = safe_react_code(app_code)
    preview_html = normalize_preview_html(preview_html, display_prompt, kind="app")
    preview_html = replace_images_with_real(preview_html, domain_image_hint(requirement_context, display_prompt))

    project = {
        "framework": "react",
        "entryFile": "src/App.tsx",
        "previewUrl": "",
        "files": {
            "src/App.tsx": app_code,
            "preview.html": preview_html,
        },
    }

    return project
