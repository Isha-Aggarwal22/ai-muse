from services.requirements.requirement_intelligence import (
    analyze_requirements,
    normalize_requirement_context,
)


def understand_product(requirement_context: dict):

    product = requirement_context.get("product", {})
    requirement_context["product_scope"] = {
        "application_type": requirement_context.get("application_type") or requirement_context.get("project_type"),
        "domain": product.get("domain", ""),
        "primary_goal": product.get("goal", ""),
        "target_users": requirement_context.get("target_users", []),
    }

    return requirement_context


def extract_requirements(requirement_context: dict):

    explicit = requirement_context.get("functional_requirements") or []
    core_features = requirement_context.get("features", {}).get("core", [])
    requirement_context["explicit_requirements"] = list(dict.fromkeys(explicit + core_features))

    return requirement_context


def infer_requirements(requirement_context: dict):

    # Keep inferred scope separate so generation can distinguish it from the
    # user's stated requirements. The model is responsible for making only
    # high-confidence inferences.
    requirement_context.setdefault("inferred_requirements", [])

    return requirement_context


def detect_gaps(requirement_context: dict):

    requirement_context.setdefault("missing_requirements", [])

    return requirement_context


def plan_clarification(requirement_context: dict):

    question = requirement_context.get("clarification_question", "")
    requirement_context["clarification_questions"] = [question] if question else []

    return requirement_context


def build_requirement_context(
    message: str,
    model: str,
    context=None,
):

    requirement_context = analyze_requirements(
        message=message,
        model=model,
        context=context,
    )

    requirement_context = normalize_requirement_context(requirement_context)
    requirement_context = understand_product(
        requirement_context
    )

    requirement_context = extract_requirements(
        requirement_context
    )

    requirement_context = infer_requirements(
        requirement_context
    )

    requirement_context = detect_gaps(
        requirement_context
    )

    requirement_context = plan_clarification(
        requirement_context
    )
    requirement_context["is_complete"] = (
        len(requirement_context.get("missing_requirements", [])) == 0
)

    return requirement_context
