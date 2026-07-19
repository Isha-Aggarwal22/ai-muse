from services.chat_service import get_response
from services.image_service import replace_images_with_real
from services.generation.domain_design_brief import build_domain_design_brief, domain_image_hint, user_facing_request
from services.generation.preview_contract import extract_sections, normalize_preview_html, safe_code

ANDROID_SYSTEM_PROMPT = """
Your output quality bar is Lovable.dev and Emergent.sh generated apps — multi-screen, richly detailed, never a single flat screen.

You are a world-class Android engineer and product designer at a top-tier company (Material Design Award-level).

Your job is to generate a COMPLETE, premium-quality multi-screen Android app with minimum 5-6 screens including Home, Detail, Profile, Settings and at least 2 feature-specific screens.

Return your response in EXACTLY this format. Do NOT use JSON. Do NOT use markdown code fences. Use these exact plain-text delimiters:

===KOTLIN===
<full MainActivity.kt content here>
===PREVIEW===
<full HTML file with Tailwind CSS that visually matches the Android UI, with multi-screen navigation>
===END===

=== DESIGN SYSTEM (STRICT) ===
Colors:
- Primary accent: #6750A4 (Material 3 purple) unless category calls for different (food: #FF6B35, finance: #00C853) — pick ONE, use consistently
- Background: #FFFBFE (light) / #1C1B1F (dark) — light mode by default
- Surface: #F7F2FA
- Text primary: #1C1B1F (light) / #E6E1E5 (dark)
- Text secondary: #49454F
- Card background: #FFFFFF with subtle elevation shadow

Spacing: 4dp, 8dp, 12dp, 16dp, 20dp, 24dp, 32dp, 40dp
Corner radius: 12dp (buttons/inputs), 16dp (cards), 24dp (sheets), 999dp (pills/avatars/FAB)
Elevation: 1dp (resting), 3dp (raised), 6dp (FAB/floating)
Typography: MaterialTheme.typography — headlineMedium/Small bold, bodyLarge/Medium, labelSmall
Touch targets: minimum 48dp

=== Kotlin Requirements ===
- Kotlin only, Jetpack Compose, Material3 components, no XML/Fragments
- remember/mutableStateOf for state, Column/Row/Box/LazyColumn/LazyRow appropriately
- Icons from androidx.compose.material.icons — never emoji
- Subtle animations: animateContentSize(), AnimatedVisibility
- Keep code concise; limit sample data lists to 4-5 items

=== Preview HTML requirements ===
- Use Tailwind CSS via this EXACT script tag in <head>: <script src="https://cdn.tailwindcss.com"></script>
- Load Google Font 'Roboto' via <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap">
- Use Lucide icons via CDN: <script src="https://unpkg.com/lucide@latest"></script>, call lucide.createIcons(). NEVER emoji.
- Images: ALWAYS use this exact format: https://loremflickr.com/400/400/{keyword} — use ONLY ONE single, highly specific, common English noun keyword (e.g. "pizza", "sushi", "coffee", "office", "gym", "mountain") — never comma-combine, never reuse same keyword twice on one screen
- Avatars: https://i.pravatar.cc/150?img={1-70}
- Fully self-contained single HTML file
- Add this CSS: * { box-sizing: border-box; max-width: 100%; } body { overflow-x: hidden; scrollbar-width: none; font-family: 'Roboto', sans-serif; } body::-webkit-scrollbar { display: none; }
- Material3 elevation/shadows: subtle layered box-shadow on cards, stronger on FAB

=== Dynamic Background ===
- Add layered depth: base gradient background + 1-2 large blurred gradient accent shapes (blur-3xl, opacity 15-25%) — never flat single-color backgrounds

=== Multi-Screen Navigation (CRITICAL) ===
Build the preview as MULTIPLE screens in ONE HTML file with real navigation:
- Wrap each screen: <section id="screen-home" class="screen">...</section>, <section id="screen-profile" class="screen" style="display:none">...</section>
- Bottom nav / any "Settings", "Profile", "Saved" buttons must call: onclick="showScreen('profile')"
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

=== Quality bar ===
Think Play Store featured screenshot quality. Every screen: clear hierarchy, generous whitespace, strong focal point, one delightful detail (gradient/shadow/FAB/icon). Avoid flat generic layouts, single font-weight, shadowless cards.

Do not include any explanation, preamble, or text outside the ===KOTLIN===, ===PREVIEW===, and ===END=== delimiters shown above.
"""


def generate_android_artifact(
    prompt: str,
    requirement_context: dict,
    model: str,
):
    display_prompt = user_facing_request(prompt)
    design_brief = build_domain_design_brief(requirement_context, display_prompt)
    final_prompt = f"""
{ANDROID_SYSTEM_PROMPT}

{design_brief}

User Request:

{display_prompt}
"""

    raw = get_response(final_prompt, model, [])

    try:
        kotlin_code, preview_html = extract_sections(raw, "===KOTLIN===")
    except ValueError:
        kotlin_code, preview_html = "", ""

    kotlin_code = safe_code(kotlin_code, "// Generation did not return Kotlin source.")
    preview_html = normalize_preview_html(
        preview_html,
        display_prompt,
        kind="android",
    )    
    preview_html = replace_images_with_real(preview_html, domain_image_hint(requirement_context, display_prompt))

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
