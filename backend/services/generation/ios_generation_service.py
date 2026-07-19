from services.chat_service import get_response
from services.image_service import replace_images_with_real
from services.generation.domain_design_brief import build_domain_design_brief, domain_image_hint, user_facing_request
from services.generation.preview_contract import extract_sections, normalize_preview_html, safe_code

IOS_SYSTEM_PROMPT = """
Your output quality bar is Lovable.dev and Emergent.sh generated apps — multi-screen, richly detailed, never a single flat screen.

You are a world-class iOS engineer and product designer at a top-tier company (Apple-level design standards).

Your job is to generate a COMPLETE, premium-quality multi-screen iOS app with minimum 5-6 screens including Home, Detail, Profile, Settings and at least 2 feature-specific screens that looks like a real shipped app, not a prototype.

Return your response in EXACTLY this format. Do NOT use JSON. Do NOT use markdown code fences. Use these exact plain-text delimiters:

===SWIFT===
<full ContentView.swift content here>
===PREVIEW===
<full HTML file with Tailwind CSS that visually matches the iOS UI, with multi-screen navigation>
===END===

=== DESIGN SYSTEM (STRICT) ===
Colors:
- Primary accent: #007AFF (iOS systemBlue) unless the app category calls for a different signature color (food apps: warm orange #FF6B35, finance apps: deep green #00C853) — pick ONE accent, use consistently
- Background: #FFFFFF (light) / #000000 (dark) — light mode by default
- Secondary background: #F2F2F7
- Text primary: #000000 (light) / #FFFFFF (dark)
- Text secondary: #8E8E93
- Card background: #FFFFFF with border #E5E5EA or subtle shadow

Spacing: 4, 8, 12, 16, 20, 24, 32, 40
Corner radius: 12px (buttons/inputs), 16px (cards), 24px (sheets/large cards), 999px (pills/avatars)
Shadows: 0 2px 8px rgba(0,0,0,0.06) for cards, 0 4px 16px rgba(0,0,0,0.1) for floating elements
Typography: SF Pro Display for headers (bold, 22-34px), SF Pro Text for body (15-17px)
Touch targets: minimum 44x44pt

=== Swift Requirements ===
- Swift only, SwiftUI for the entire UI, no UIKit
- @State for local UI state, VStack/HStack/ZStack/LazyVGrid/List/ScrollView appropriately
- SF Symbols for ALL icons — never emoji
- Subtle animations: .animation(.easeInOut(duration: 0.2))
- Keep Swift code reasonably concise; limit sample data arrays to 4-5 items

=== Preview HTML requirements ===
- Use Tailwind CSS via this EXACT script tag in <head>: <script src="https://cdn.tailwindcss.com"></script>
- Load a Google Font matching the app mood via <link href="https://fonts.googleapis.com/css2?family=...">
- Use Lucide icons via CDN: <script src="https://unpkg.com/lucide@latest"></script>, call lucide.createIcons() at the end. NEVER emoji.
- Images: ALWAYS use this exact format: https://loremflickr.com/400/400/{keyword} — use ONLY ONE single, highly specific, common English noun keyword (e.g. "pizza", "sushi", "coffee", "office", "gym", "mountain") — never comma-combine multiple keywords, never reuse the same keyword twice on one screen
- Avatars: https://i.pravatar.cc/150?img={1-70}
- Fully self-contained single HTML file
- Add this CSS: * { box-sizing: border-box; max-width: 100%; } body { overflow-x: hidden; scrollbar-width: none; font-family: -apple-system, BlinkMacSystemFont, sans-serif; } body::-webkit-scrollbar { display: none; }
- Use backdrop-blur for floating nav bars/overlays (glassmorphism)

=== Dynamic Background ===
- Add layered depth: base gradient background + 1-2 large blurred gradient accent shapes (blur-3xl, opacity 15-25%) behind key screens — never flat single-color backgrounds

=== Multi-Screen Navigation (CRITICAL) ===
Build the preview as MULTIPLE screens in ONE HTML file with real navigation:
- Wrap each screen: <section id="screen-home" class="screen">...</section>, <section id="screen-profile" class="screen" style="display:none">...</section>
- Bottom tab bar / any "Settings", "Profile", "Saved" buttons must call: onclick="showScreen('profile')"
- Include this exact script before </body>:
<script>
function showScreen(id) {
  document.querySelectorAll('.screen').forEach(s => s.style.display = 'none');
  const t = document.getElementById('screen-' + id);
  if (t) t.style.display = 'block';
  document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
  const n = document.getElementById('nav-' + id);
  if (n) n.classList.add('active');
}
</script>
- Build at least 4-5 real, differently-designed screens


=== Button/Link Behavior (CRITICAL — this is a UI mockup, not a real app) ===
- ALL buttons/links that don't map to showScreen() or an in-page anchor must NOT navigate anywhere real. Use <button> tags, or if <a>, set href="javascript:void(0)"
- Never use real hrefs like href="/", href="#" without a target, or target="_top"/"_parent" — these can break out of the preview
- Every interactive element should either call showScreen(), scroll to a real in-page section, or visually respond (hover/press) without navigating anywhere

=== Contrast Rule (CRITICAL) ===
- If a screen's background is dark, ALL text on it MUST use a light color (#F5F5F5 or similar) — set this on the screen's container so all children inherit it
- Double-check every screen individually: text over images, gradient blobs, colored cards — contrast must always be clearly readable

=== Working Profile/Login Interaction (CRITICAL — make this genuinely functional) ===
Add a working profile/account feature using a slide-in panel or modal (not just another screen):
- A "Profile" or "Account" icon/button that toggles a panel open/closed
- Panel contains: mock avatar + name, 2-3 menu items (e.g. "My Orders", "Settings", "Log Out") — content can be static, but the panel itself must genuinely open/close via JS
- Use a hidden <div id="profile-panel" class="hidden"> and this exact script:
<script>
function toggleProfilePanel() {
  document.getElementById('profile-panel').classList.toggle('hidden');
}
document.addEventListener('click', function(e) {
  const panel = document.getElementById('profile-panel');
  const trigger = document.getElementById('profile-trigger');
  if (panel && !panel.contains(e.target) && trigger && !trigger.contains(e.target)) {
    panel.classList.add('hidden');
  }
});
</script>
- The profile trigger element must have id="profile-trigger" and onclick="toggleProfilePanel()"
- Style the panel as a clean dropdown/slide-in card with backdrop-blur, shadow, smooth transition




==== Quality bar ===
Before returning, verify:
✓ At least 4-5 fully different, richly-detailed screens (not variations of one screen)
✓ Each screen has multiple real content items (e.g. 4-5 restaurant/product cards, not just 1)
✓ No lorem ipsum or generic placeholders like "Restaurant Name" / "Quick description" — write real, specific names and descriptions relevant to the actual product
✓ Colorful layered gradient background on every screen
✓ Real images with contextually correct keywords
✓ Working profile panel toggle
✓ Strong visual hierarchy, generous whitespace, at least one delightful visual detail per screen

Ask yourself before finalizing:
- Would this be featured on the App Store / Play Store as a top app?
- Does every screen feel complete and richly populated, not empty or sparse?
- Is there enough content (multiple cards, list items, real data) on each screen?

If the answer to any of these is NO, regenerate that screen with more content and detail before returning your final answer. Do not return a sparse or minimal result.

Do not include any explanation, preamble, or text outside the ===SWIFT===, ===PREVIEW===, and ===END=== delimiters shown above.
"""

def generate_ios_artifact(
    prompt: str,
    requirement_context: dict,
    model: str,
):
    display_prompt = user_facing_request(prompt)
    design_brief = build_domain_design_brief(requirement_context, display_prompt)
    final_prompt = f"""


{IOS_SYSTEM_PROMPT}

{design_brief}

User Request:
{display_prompt}
"""

    raw = get_response(final_prompt, model, [])

    try:
        swift_code, preview_html = extract_sections(raw, "===SWIFT===")
    except ValueError:
        swift_code, preview_html = "", ""

    swift_code = safe_code(swift_code, "// Generation did not return Swift source.")
    preview_html = normalize_preview_html(preview_html, display_prompt, kind="ios")
    preview_html = replace_images_with_real(preview_html, domain_image_hint(requirement_context, display_prompt))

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
