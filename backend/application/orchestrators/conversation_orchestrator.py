from sqlalchemy.orm import Session

from application.orchestrators.requirement_orchestrator import RequirementOrchestrator
from application.orchestrators.generation_orchestrator import GenerationOrchestrator


class ConversationOrchestrator:

    def __init__(self, db: Session):

        self.db = db

        self.requirement_orchestrator = RequirementOrchestrator()

        self.generation_orchestrator = GenerationOrchestrator()

    def analyze_requirements(
        self,
        message: str,
        model: str,
        context: list,
    ):

        return self.requirement_orchestrator.analyze(
            message=message,
            model=model,
            context=context,
        )
    
    def generate_artifact(
    self,
    requirement_context: dict,
    message: str,
    model: str,
):

        return self.generation_orchestrator.generate(
            requirement_context=requirement_context,
            message=message,
            model=model,
        )