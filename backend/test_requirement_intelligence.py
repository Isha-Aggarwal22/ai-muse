from services.requirement_orchestrator import build_requirement_context
from services.design_planner import build_design_specification

context = build_requirement_context(
    message="Build a food delivery app for students",
    model="gemini",
    context=[]
)

design = build_design_specification(
    requirement_context=context,
    model="openai"
)

print(design)