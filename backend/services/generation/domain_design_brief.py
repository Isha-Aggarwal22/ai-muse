"""Translate requirement intelligence into unambiguous UI-generation direction."""

from __future__ import annotations


DOMAIN_PROFILES = {
    "hospital": {
        "palette": "clean healthcare: white and soft-slate surfaces, confident medical blue, teal highlights, calm high-contrast typography",
        "images": "doctors, patients, hospital, healthcare, clinic, laboratory, pharmacy",
        "modules": "Dashboard, Patients, Doctors, Appointments, Medical Records, Laboratory, Pharmacy, Billing, Staff Management, Reports",
    },
    "finance": {
        "palette": "professional finance: deep navy and ink surfaces, disciplined blue accents, restrained emerald for positive trends",
        "images": "finance, payment, banking, analyst, creditcard, investment",
        "modules": "Overview, Accounts, Transactions, Payments, Cards, Budgets, Analytics, Reports, Settings",
    },
    "restaurant": {
        "palette": "warm hospitality: charcoal or cream surfaces with terracotta, amber, and warm red accents",
        "images": "restaurant, food, chef, kitchen, dining, coffee",
        "modules": "Menu, Orders, Reservations, Tables, Kitchen, Customers, Staff, Reports",
    },
    "ecommerce": {
        "palette": "polished commerce: neutral surfaces with a decisive brand accent and clear conversion hierarchy",
        "images": "shopping, product, fashion, package, store, delivery",
        "modules": "Storefront, Catalog, Product Detail, Cart, Checkout, Orders, Customers, Inventory, Analytics",
    },
    "education": {
        "palette": "fresh and friendly education: airy whites, indigo or blue primary, optimistic teal and yellow details",
        "images": "students, classroom, teacher, books, campus, learning",
        "modules": "Dashboard, Courses, Lessons, Assignments, Calendar, Students, Teachers, Grades, Reports",
    },
    "travel": {
        "palette": "aspirational travel: deep ocean or midnight base with sky blue, turquoise, and warm sunset accents",
        "images": "travel, destination, hotel, beach, mountain, airplane",
        "modules": "Discover, Search, Destinations, Itineraries, Bookings, Payments, Saved Trips, Profile",
    },
}


def user_facing_request(prompt: str) -> str:
    """Remove the clarification envelope before it reaches a UI-generating LLM."""
    value = (prompt or "").strip()
    if value.startswith("Original Request:\n"):
        value = value.removeprefix("Original Request:\n")
        value = value.split("\n\nApproved Requirement Context:", 1)[0]
    return value.strip()


def domain_image_hint(requirement_context: dict, prompt: str) -> str:
    """A safe fallback image subject when a generated preview asks for SaaS stock."""
    key = _domain_key(requirement_context if isinstance(requirement_context, dict) else {}, user_facing_request(prompt))
    subjects = DOMAIN_PROFILES.get(key, {}).get("images", "")
    return subjects.split(",")[0].strip()


def _domain_key(context: dict, prompt: str) -> str:
    product = context.get("product") if isinstance(context.get("product"), dict) else {}
    searchable = " ".join(
        str(value) for value in (
            prompt,
            product.get("domain", ""),
            product.get("category", ""),
            product.get("description", ""),
            context.get("application_type", ""),
        )
    ).lower()
    aliases = {
        "hospital": ("hospital", "healthcare", "clinic", "medical", "patient"),
        "finance": ("finance", "bank", "banking", "payment", "fintech", "investment"),
        "restaurant": ("restaurant", "food", "cafe", "dining", "delivery"),
        "ecommerce": ("ecommerce", "e-commerce", "store", "marketplace", "shopping", "retail"),
        "education": ("school", "education", "learning", "student", "university", "course"),
        "travel": ("travel", "tourism", "hotel", "trip", "booking", "destination"),
    }
    return next((key for key, terms in aliases.items() if any(term in searchable for term in terms)), "")


def build_domain_design_brief(requirement_context: dict, prompt: str) -> str:
    context = requirement_context if isinstance(requirement_context, dict) else {}
    prompt = user_facing_request(prompt)
    product = context.get("product") if isinstance(context.get("product"), dict) else {}
    domain = _domain_key(context, prompt)
    profile = DOMAIN_PROFILES.get(domain, {})
    features = context.get("features") if isinstance(context.get("features"), dict) else {}
    modules = context.get("core_modules") or features.get("core", [])
    if not isinstance(modules, list):
        modules = []
    # Domain management products have non-negotiable operational areas. Keep
    # inferred requirements, then fill any omitted standard modules so a
    # hospital system cannot degrade into a generic dashboard.
    if profile:
        modules = list(dict.fromkeys(modules + profile["modules"].split(", ")))
    roles = context.get("roles") or context.get("target_users") or []
    navigation = context.get("navigation", {}).get("items", []) if isinstance(context.get("navigation"), dict) else []
    functional = context.get("functional_requirements") or context.get("explicit_requirements") or []

    def joined(values: object) -> str:
        return ", ".join(str(value) for value in values) if isinstance(values, list) else ""

    return f"""
=== PRIVATE PRODUCT DESIGN BRIEF — NEVER RENDER THIS BRIEF ===
This is internal instruction only. Never display or paraphrase labels such as
"Requirement Context", "Updated Requirement Context", "Modules", JSON, or
the brief itself in App.tsx or preview HTML. The user must see only the finished product UI.

Product: {product.get('name') or prompt}
Domain: {product.get('domain') or domain or 'not specified'}
Application type: {context.get('application_type') or context.get('project_type') or 'application'}
Goal: {product.get('goal', '')}
Primary users / roles: {joined(roles)}
Required modules: {joined(modules)}
Required functionality: {joined(functional)}
Required navigation: {joined(navigation)}
Workflows: {joined(context.get('workflows', []))}

Domain visual identity: {profile.get('palette', 'derive a polished, domain-appropriate palette from the product.')}
Approved image subjects only: {profile.get('images', 'use images directly relevant to the stated domain.')}

IMPLEMENTATION RULES:
- Build the actual product implied by the brief, never a generic startup/SaaS landing page.
- For an operational system, dashboard, portal, management product, or mobile app: use a real app shell with domain navigation. Every required module must appear as a usable navigation destination, screen, tab, or detailed panel with realistic domain data and workflows.
- Do not substitute generic features ("growth", "teams", "insights") for domain modules.
- Use the domain visual identity consistently in both the React code and HTML preview.
- Every photo or illustration must use one of the approved image subjects; do not use generic office, laptop, abstract SaaS, or unrelated imagery unless it is explicitly relevant.
=== END PRIVATE BRIEF ===
"""
