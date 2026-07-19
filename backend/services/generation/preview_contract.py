"""Helpers that make LLM-generated previews safe to persist and render.

The model is allowed to be creative; the artifact contract is not.  This module
keeps delimiter mistakes or markdown wrappers from becoming visible in an iframe.
"""

from __future__ import annotations

import html
import re
from typing import Tuple


def strip_code_fences(value: str) -> str:
    value = (value or "").strip()
    value = re.sub(r"^```(?:html|tsx|typescript|jsx|javascript|swift|kotlin)?\s*", "", value, flags=re.I)
    return re.sub(r"\s*```$", "", value).strip()


def extract_sections(raw: str, code_marker: str) -> Tuple[str, str]:
    """Extract a code section and an HTML preview, accepting harmless wrappers."""
    raw = raw or ""
    code_name = code_marker.strip("=").strip()
    code_pattern = r"===\s*" + re.escape(code_name) + r"\s*===\s*(.*?)\s*===\s*PREVIEW\s*==="
    preview_pattern = r"===\s*PREVIEW\s*===\s*(.*?)(?:\s*===\s*END\s*===|\s*$)"
    code_match = re.search(code_pattern, raw, flags=re.S | re.I)
    preview_match = re.search(preview_pattern, raw, flags=re.S | re.I)
    if preview_match:
        return strip_code_fences(code_match.group(1) if code_match else ""), strip_code_fences(preview_match.group(1))

    # Providers occasionally omit a delimiter while still returning a valid
    # standalone preview. Recover that HTML instead of discarding it.
    html_start = re.search(r"<!doctype\s+html\b|<html\b", raw, flags=re.I)
    if html_start:
        return strip_code_fences(raw[:html_start.start()]), strip_code_fences(raw[html_start.start():])
    raise ValueError("missing generation preview")


def _domain_app_fallback(product_name: str) -> str:
    """A useful app UI when an LLM response is genuinely unusable."""
    text = product_name.lower()
    profiles = {
        "hospital": ("CareFlow", "Hospital Management", "#1677ff", "#0ea5a4", ["Dashboard", "Patients", "Doctors", "Appointments", "Medical Records", "Laboratory", "Pharmacy", "Billing", "Staff", "Reports"], ["1,284", "42", "86", "12"], ["Patients", "Doctors on duty", "Today’s appointments", "Lab results pending"]),
        "finance": ("Northstar", "Financial Operations", "#2563eb", "#0f172a", ["Overview", "Accounts", "Transactions", "Payments", "Cards", "Budgets", "Analytics", "Reports", "Settings"], ["$248k", "1,842", "98.4%", "24"], ["Cash flow", "Transactions", "Collection rate", "Payments due"]),
        "restaurant": ("Tableline", "Restaurant Operations", "#ea580c", "#f59e0b", ["Overview", "Orders", "Reservations", "Menu", "Tables", "Kitchen", "Customers", "Staff", "Reports"], ["126", "18", "4.8", "$8.4k"], ["Orders today", "Open tables", "Guest rating", "Today’s sales"]),
        "ecommerce": ("Mercato", "Commerce Operations", "#7c3aed", "#ec4899", ["Overview", "Catalog", "Orders", "Customers", "Inventory", "Shipping", "Promotions", "Analytics", "Settings"], ["$24.8k", "186", "2,941", "38"], ["Revenue today", "Orders", "Active customers", "Low-stock items"]),
        "education": ("Campus", "Learning Management", "#4f46e5", "#14b8a6", ["Dashboard", "Courses", "Lessons", "Assignments", "Calendar", "Students", "Teachers", "Grades", "Reports"], ["2,480", "128", "34", "91%"], ["Active students", "Educators", "Live classes", "Completion rate"]),
        "travel": ("Wayfinder", "Travel Operations", "#0284c7", "#14b8a6", ["Overview", "Bookings", "Destinations", "Itineraries", "Customers", "Payments", "Partners", "Analytics", "Settings"], ["328", "$42k", "94%", "18"], ["Upcoming bookings", "Booking value", "Guest satisfaction", "Destinations"]),
    }
    aliases = {"hospital": ("hospital", "health", "clinic", "medical", "patient"), "finance": ("finance", "bank", "payment", "fintech"), "restaurant": ("restaurant", "food", "cafe", "dining"), "ecommerce": ("ecommerce", "e-commerce", "store", "shopping", "retail"), "education": ("school", "education", "student", "learning", "course"), "travel": ("travel", "trip", "hotel", "booking", "tourism")}
    key = next((name for name, terms in aliases.items() if any(term in text for term in terms)), "")
    if not key:
        return ""
    brand, title, primary, secondary, modules, values, labels = profiles[key]
    safe_product = html.escape(product_name.strip()[:80] or title)
    nav = "".join(f'<button class="nav {"active" if index == 0 else ""}" onclick="selectModule(this, \'{html.escape(module)}\')">{html.escape(module)}</button>' for index, module in enumerate(modules))
    stats = "".join(f'<article class="stat"><span>{html.escape(label)}</span><strong>{html.escape(value)}</strong><small>↗ 12% from last week</small></article>' for value, label in zip(values, labels))
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet"><style>:root{{--primary:{primary};--secondary:{secondary};--ink:#102033;--muted:#61738a}}*{{box-sizing:border-box}}body{{margin:0;background:#eef5fa;color:var(--ink);font-family:'DM Sans',sans-serif}}.shell{{min-height:100vh;display:grid;grid-template-columns:244px 1fr}}aside{{background:linear-gradient(165deg,#102b4a,#153b62);color:#dceeff;padding:24px 14px;display:flex;flex-direction:column;gap:18px}}.brand{{padding:8px 12px;font:700 21px 'Space Grotesk';color:white}}.brand i{{display:inline-grid;place-items:center;width:28px;height:28px;margin-right:9px;border-radius:9px;background:linear-gradient(135deg,var(--primary),var(--secondary));font-style:normal}}.nav{{width:100%;border:0;background:transparent;color:#bed1e4;text-align:left;padding:11px 12px;border-radius:10px;font:500 14px 'DM Sans';cursor:pointer}}.nav:hover,.nav.active{{background:#ffffff1c;color:white}}.user{{margin-top:auto;border-top:1px solid #ffffff1a;padding:18px 12px 4px;font-size:13px}}main{{padding:28px clamp(20px,4vw,52px);overflow:hidden}}header{{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:32px}}h1{{font:700 clamp(26px,4vw,37px)/1.1 'Space Grotesk';margin:0}}.sub{{color:var(--muted);margin:8px 0 0}}.pill,button.action{{border:0;border-radius:10px;padding:11px 14px;background:white;color:var(--ink);font-weight:600;box-shadow:0 6px 20px #153b6212}}button.action{{background:linear-gradient(135deg,var(--primary),var(--secondary));color:white;cursor:pointer}}.stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}.stat,.panel{{background:#fff;border:1px solid #dce7f0;border-radius:16px;box-shadow:0 10px 28px #153b6210}}.stat{{padding:19px}}.stat span,.stat small{{display:block;color:var(--muted);font-size:12px}}.stat strong{{display:block;margin:8px 0;font:700 27px 'Space Grotesk'}}.stat small{{color:#049669}}.content{{display:grid;grid-template-columns:1.45fr .8fr;gap:18px;margin-top:18px}}.panel{{padding:22px}}.panel h2{{font:600 17px 'Space Grotesk';margin:0 0 18px}}.row{{display:grid;grid-template-columns:1.2fr .8fr .7fr .6fr;gap:8px;padding:13px 0;border-top:1px solid #edf2f6;font-size:13px}}.row:first-of-type{{color:var(--muted);font-size:11px;text-transform:uppercase;border-top:0}}.tag{{width:max-content;padding:5px 9px;border-radius:999px;background:#e7f7f4;color:#087c74;font-size:11px;font-weight:700}}.schedule{{padding:14px 0;border-top:1px solid #edf2f6;display:flex;gap:12px;align-items:center}}.time{{color:var(--primary);font-weight:700;font-size:12px;width:46px}}.avatar{{width:34px;height:34px;border-radius:10px;background:linear-gradient(135deg,#d9efff,#d7f7ef)}}@media(max-width:860px){{.shell{{grid-template-columns:1fr}}aside{{display:none}}.stats{{grid-template-columns:repeat(2,1fr)}}.content{{grid-template-columns:1fr}}}}@media(max-width:460px){{.stats{{grid-template-columns:1fr}}main{{padding:20px}}.row{{grid-template-columns:1fr 1fr}}.row span:nth-child(3),.row span:nth-child(4){{display:none}}}}</style></head><body><div class="shell"><aside><div class="brand"><i>✦</i>{brand}</div><nav>{nav}</nav><div class="user"><b>Alex Morgan</b><br><span>System administrator</span></div></aside><main><header><div><h1 id="page-title">{title} Dashboard</h1><p class="sub">{safe_product} · Live operational overview</p></div><div><button class="pill">Today, 24 July</button> <button class="action">+ New record</button></div></header><section class="stats">{stats}</section><section class="content"><article class="panel"><h2>Today’s activity</h2><div class="row"><span>Record</span><span>Owner</span><span>Status</span><span>Time</span></div><div class="row"><b>Priority review</b><span>Care team</span><span class="tag">Confirmed</span><span>09:30</span></div><div class="row"><b>New request</b><span>Operations</span><span class="tag">In progress</span><span>11:15</span></div><div class="row"><b>Daily follow-up</b><span>Front desk</span><span class="tag">Scheduled</span><span>14:00</span></div></article><article class="panel"><h2>Upcoming schedule</h2><div class="schedule"><span class="time">10:00</span><span class="avatar"></span><div><b>Team review</b><br><small>30 min · Main workspace</small></div></div><div class="schedule"><span class="time">13:30</span><span class="avatar"></span><div><b>Service update</b><br><small>45 min · Operations</small></div></div><div class="schedule"><span class="time">16:00</span><span class="avatar"></span><div><b>Daily handover</b><br><small>20 min · All teams</small></div></div></article></section></main></div><script>function selectModule(button,name){{document.querySelectorAll('.nav').forEach(item=>item.classList.remove('active'));button.classList.add('active');document.getElementById('page-title').textContent=name;}}</script></body></html>'''


def _fallback_preview(product_name: str, kind: str) -> str:
    domain_preview = _domain_app_fallback(product_name)
    if domain_preview:
        return domain_preview
    product = html.escape(product_name.strip()[:80] or "Your new product")
    app_copy = "Command center" if kind == "app" else "A polished digital experience"
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<style>:root{{color-scheme:dark}}*{{box-sizing:border-box}}body{{margin:0;min-height:100vh;overflow-x:hidden;background:#090b17;color:#f8fafc;font-family:'DM Sans',sans-serif}}.orb{{position:fixed;border-radius:999px;filter:blur(80px);opacity:.35;pointer-events:none}}.a{{width:420px;height:420px;background:#7c3aed;top:-160px;left:-100px}}.b{{width:360px;height:360px;background:#0891b2;right:-120px;bottom:-100px}}main{{position:relative;max-width:1120px;margin:auto;padding:32px 24px 80px}}nav{{display:flex;align-items:center;justify-content:space-between;padding:14px 18px;border:1px solid #ffffff1c;background:#ffffff0d;backdrop-filter:blur(18px);border-radius:18px}}.brand{{font-family:'Space Grotesk';font-weight:700}}button{{border:0;border-radius:12px;padding:11px 16px;background:linear-gradient(135deg,#8b5cf6,#06b6d4);color:white;font-weight:700;cursor:pointer}}.hero{{padding:108px 0 72px;max-width:760px}}h1{{font:700 clamp(2.8rem,7vw,5.6rem)/.98 'Space Grotesk';letter-spacing:-.06em;margin:0 0 24px}}p{{color:#cbd5e1;font-size:1.1rem;line-height:1.7}}.eyebrow{{color:#a78bfa;font-weight:700;text-transform:uppercase;letter-spacing:.13em;font-size:.75rem}}.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}.card{{padding:26px;border:1px solid #ffffff18;border-radius:22px;background:linear-gradient(145deg,#ffffff12,#ffffff05);box-shadow:0 16px 40px #0004}}.card strong{{font:600 1.15rem 'Space Grotesk'}}.dot{{display:inline-block;width:10px;height:10px;background:#34d399;border-radius:50%;margin-right:8px}}@media(max-width:700px){{.grid{{grid-template-columns:1fr}}.hero{{padding-top:76px}}nav span{{display:none}}}}</style></head>
<body><div class="orb a"></div><div class="orb b"></div><main><nav><div class="brand">{product}</div><span>Built with AI-MUSE</span><button onclick="document.getElementById('details').scrollIntoView({{behavior:'smooth'}})">Explore</button></nav><section class="hero"><div class="eyebrow">Ready to customize</div><h1>{app_copy}, ready for the next great idea.</h1><p>This resilient preview was prepared while the full design is being refined. Its visual system, hierarchy, and responsive foundation are ready to build on.</p><button onclick="document.getElementById('details').scrollIntoView({{behavior:'smooth'}})">View experience</button></section><section id="details" class="grid"><article class="card"><span class="dot"></span><strong>Intentional hierarchy</strong><p>Clear information architecture with confident spacing.</p></article><article class="card"><span class="dot"></span><strong>Premium visual language</strong><p>Layered surfaces, gradients, and modern typography.</p></article><article class="card"><span class="dot"></span><strong>Responsive by default</strong><p>Designed to feel composed at every screen size.</p></article></section></main></body></html>'''


def normalize_preview_html(value: str, product_name: str, kind: str = "site") -> str:
    """Return a complete document, never model prose or source code."""
    value = strip_code_fences(value)
    lower = value.lower()
    # Requirement analysis is an internal control-plane artifact. If a model
    # mistakenly turns it into UI, fail closed rather than exposing it to the
    # user in the iframe.
    # Remove accidentally leaked internal requirement context instead of
    # discarding the entire preview.
    for marker in (
        "Updated Requirement Context",
        "Approved Requirement Context",
        "Private Product Design Brief",
    ):
        pattern = rf".*?{re.escape(marker)}.*?(?=<!doctype|<html)"
        value = re.sub(pattern, "", value, flags=re.I | re.S)

    lower = value.lower()
    # Mobile previews often omit <html> but still contain valid UI.
    if kind in ("android", "ios"):
        if re.search(r"<(main|section|div|article|nav)", lower, flags=re.I):
            value = (
                '<!doctype html><html lang="en"><head>'
                '<meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                '</head><body>'
                + value +
                "</body></html>"
            )
            return value
    if not re.search(
        r"<(html|body|main|section|div|article|nav)",
        lower,
        flags=re.I,
    ):
        return _fallback_preview(product_name, kind)
    if "<html" in lower:
        start = lower.find("<html")
        end = lower.rfind("</html>")
        value = value[start : end + 7] if end != -1 else value[start:]
    elif "<body" in lower:
        value = "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"></head>" + value + "</html>"
    else:
        value = "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"></head><body>" + value + "</body></html>"
    value = re.sub(r"<base\b[^>]*>", "", value, flags=re.I)
    value = re.sub(r"\s+target\s*=\s*(['\"]?)(?:_top|_parent)\1", "", value, flags=re.I)
    return value


def safe_code(value: str, fallback: str) -> str:
    value = strip_code_fences(value)
    return value if len(value) >= 24 else fallback


def safe_react_code(value: str) -> str:
    """Reject obvious delimiter/prose/HTML failures before saving App.tsx."""
    value = strip_code_fences(value)
    looks_like_component = bool(re.search(r"\bexport\s+default\b", value))
    invalid = any(token in value.lower() for token in ("===preview", "===app", "<html", "<!doctype"))
    if looks_like_component and len(value) >= 40 and not invalid:
        return value
    return (
        "export default function App() {\n"
        "  return <main className=\"min-h-screen bg-slate-950 p-8 text-white\">"
        "Preview unavailable.</main>;\n"
        "}\n"
    )
