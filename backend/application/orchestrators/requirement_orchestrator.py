from domain.analyzers.requirement_analyzer import analyze_requirements


class RequirementOrchestrator:

    def analyze(
        self,
        message: str,
        model: str,
        context: list,
    ):
        """
        Executes Requirement Intelligence.

        Responsibilities:
        - Analyze user requirements
        - Build structured requirement context
        - Return JSON
        """

        requirement_context = analyze_requirements(
            message=message,
            model=model,
            context=context,
        )

        return requirement_context