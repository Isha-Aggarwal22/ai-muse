import json
import re

from prompts.requirement_intelligence_prompt import (
    REQUIREMENT_INTELLIGENCE_PROMPT,
)
import logging
logger = logging.getLogger(__name__)
from schemas.requirement_schema import REQUIREMENT_CONTEXT
from services.llm.ai_service import ai_service


DEFAULT_CLARIFICATION_OPTIONS = {
    "dashboard": [
        "Admin Dashboard", "Analytics Dashboard", "CRM Dashboard",
        "Hospital Dashboard", "School Dashboard", "Finance Dashboard",
        "HR Dashboard", "Operations Dashboard",
    ],
    "mobile": [
        "E-commerce", "Hospital Management", "Food Delivery",
        "School Management", "Banking", "Fitness", "Travel",
        "Portfolio", "Social Media", "Other",
    ],
    "website": [
        "SaaS Product", "E-commerce Store", "Restaurant", "Portfolio",
        "Agency", "Healthcare", "Education", "Other",
    ],
}


def _fallback_options(requirement_context: dict) -> list[str]:
    project_type = requirement_context.get("project_type", "")
    platform = requirement_context.get("platform", "")
    if project_type == "dashboard":
        return DEFAULT_CLARIFICATION_OPTIONS["dashboard"]
    if platform in {"android", "ios"} or project_type == "mobile_application":
        return DEFAULT_CLARIFICATION_OPTIONS["mobile"]
    return DEFAULT_CLARIFICATION_OPTIONS["website"]


def normalize_requirement_context(requirement_context: dict) -> dict:
    """Enforce the product-brief and clickable-clarification contract."""
    if not isinstance(requirement_context, dict):
        return REQUIREMENT_CONTEXT.copy()

    defaults = {
        "intent": "generation",
        "artifact_type": "ui",
        "technology": "react",
        "platform": "web",
        "project_type": "website",
        "application_type": "",
        "core_modules": [],
        "functional_requirements": [],
        "target_users": [],
        "roles": [],
        "workflows": [],
        "permissions": [],
        "business_rules": [],
        "user_flows": [],
        "constraints": [],
        "assumptions": [],
        "missing_requirements": [],
        "clarification_required": False,
        "clarification_question": "",
        "clarification_topic": "",
        "clarification_options": [],
        "confidence": 0.0,
    }
    for key, value in defaults.items():
        requirement_context.setdefault(key, value)
    if not isinstance(requirement_context.get("product"), dict):
        requirement_context["product"] = {}
    for key in ("name", "domain", "category", "goal", "description"):
        requirement_context["product"].setdefault(key, "")
    if not isinstance(requirement_context.get("features"), dict):
        requirement_context["features"] = {}
    for key in ("core", "optional", "future"):
        requirement_context["features"].setdefault(key, [])
    if not isinstance(requirement_context.get("screens"), dict):
        requirement_context["screens"] = {}
    for key in ("public", "authenticated", "admin"):
        requirement_context["screens"].setdefault(key, [])
    if not isinstance(requirement_context.get("navigation"), dict):
        requirement_context["navigation"] = {}
    requirement_context["navigation"].setdefault("type", "")
    requirement_context["navigation"].setdefault("items", [])
    if not isinstance(requirement_context.get("design_preferences"), dict):
        requirement_context["design_preferences"] = {}
    for key in ("style", "theme", "branding"):
        requirement_context["design_preferences"].setdefault(key, "")

    if requirement_context["clarification_required"]:
        options = requirement_context.get("clarification_options") or []
        if not isinstance(options, list):
            options = []
        options = [str(option).strip() for option in options if str(option).strip()]
        requirement_context["clarification_options"] = options[:10] or _fallback_options(requirement_context)
        if not requirement_context["clarification_question"].strip():
            requirement_context["clarification_question"] = "What type of product would you like to build?"

    return requirement_context


def apply_discovery_policy(requirement_context: dict, message: str) -> dict:
    """Guarantee a useful first decision for genuinely underspecified builds."""
    product = requirement_context.get("product", {})
    has_domain = any(product.get(key, "").strip() for key in ("domain", "category", "description", "goal"))
    words = re.findall(r"[a-z]+", (message or "").lower())
    is_short_request = len(words) <= 7
    if requirement_context.get("clarification_required") or has_domain or not is_short_request:
        return requirement_context

    if "dashboard" in words:
        requirement_context.update({
            "clarification_required": True,
            "clarification_topic": "dashboard_domain",
            "clarification_question": "What kind of dashboard do you need?",
            "clarification_options": DEFAULT_CLARIFICATION_OPTIONS["dashboard"],
            "missing_requirements": ["dashboard domain"],
        })
    elif requirement_context.get("platform") in {"android", "ios"}:
        requirement_context.update({
            "clarification_required": True,
            "clarification_topic": "application_domain",
            "clarification_question": f"What type of {requirement_context['platform'].title()} application would you like to build?",
            "clarification_options": DEFAULT_CLARIFICATION_OPTIONS["mobile"],
            "missing_requirements": ["application domain"],
        })
    elif "website" in words or "site" in words or "landing" in words:
        requirement_context.update({
            "clarification_required": True,
            "clarification_topic": "website_domain",
            "clarification_question": "What type of website would you like to build?",
            "clarification_options": DEFAULT_CLARIFICATION_OPTIONS["website"],
            "missing_requirements": ["website domain"],
        })
    return requirement_context

def analyze_requirements(
    message: str,
    model: str,
    context=None,
):

    try:

        response = ai_service.generate(
        model=model,
        message=message,
        context=context,
        system_prompt=REQUIREMENT_INTELLIGENCE_PROMPT,
    )

        logger.debug("Requirement intelligence response received")

        response = (
            response.replace("```json", "")
                    .replace("```", "")
                    .strip()
        )

        start = response.find("{")
        end = response.rfind("}")

        # JSON mila
        if start != -1 and end != -1:
            try:
                response = response[start:end + 1]
                parsed = normalize_requirement_context(json.loads(response))
                return apply_discovery_policy(parsed, message)
            except json.JSONDecodeError:
                logger.exception("Invalid JSON returned by LLM")

        # JSON nahi mila -> Normal Chat
        logger.warning("Requirement intelligence returned non-JSON response")

        return normalize_requirement_context(REQUIREMENT_CONTEXT.copy())

    except Exception:
        logger.exception("Requirement intelligence failed")
        return normalize_requirement_context(REQUIREMENT_CONTEXT.copy())
