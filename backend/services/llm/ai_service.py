from services.llm.llm_router import llm_router


class AIService:
    """
    Handles AI-specific orchestration.
    ConversationService should not directly communicate
    with language models.
    """

    def generate(
    self,
    model: str,
    message: str,
    context=None,
    system_prompt=None,
):

        context = context or []

        response = llm_router.generate(
            model=model,
            message=message,
            context=context,
            system_prompt=system_prompt,
        )

        if isinstance(response, dict):
            return response.get("text", "")

        return response


ai_service = AIService()