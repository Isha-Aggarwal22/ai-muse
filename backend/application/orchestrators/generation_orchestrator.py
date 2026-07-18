from domain.dispatcher.generation_dispatcher import dispatch_generation


class GenerationOrchestrator:

    def generate(
        self,
        requirement_context: dict,
        message: str,
        model: str,
    ):
        """
        Handles artifact generation.
        """

        return dispatch_generation(
            analysis=requirement_context,
            message=message,
            model=model,
        )