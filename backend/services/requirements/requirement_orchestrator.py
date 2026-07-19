from services.requirement_intelligence import (
    analyze_requirements,
)


def understand_product(requirement_context: dict):

    requirement_context.setdefault("product_scope", {})

    return requirement_context


def extract_requirements(requirement_context: dict):

    requirement_context.setdefault(
        "explicit_requirements",
        [],
    )

    return requirement_context


def infer_requirements(requirement_context: dict):

    requirement_context.setdefault(
        "inferred_requirements",
        [],
    )

    return requirement_context


def detect_gaps(requirement_context: dict):

    requirement_context.setdefault(
        "missing_requirements",
        [],
    )

    return requirement_context


def plan_clarification(requirement_context: dict):

    requirement_context.setdefault(
        "clarification_questions",
        [],
    )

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

    return requirement_context