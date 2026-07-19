from typing import Callable, Dict, List, Optional

from services.llm.gemini_service import get_gemini_response
from services.llm.openai_service import get_openai_response


class LLMRouter:
    """
    Central router responsible for dispatching requests
    to the selected LLM provider.
    """

    def __init__(self):
        self.providers: Dict[str, Callable] = {
            "gemini": get_gemini_response,
            "openai": get_openai_response,
        }

    def generate(
        self,
        model: str,
        message: str,
        context: Optional[List] = None,
        system_prompt: Optional[str] = None,
    ):

        context = context or []

        if model == "claude":
            return {
                "text": "Claude integration is not available yet."
            }

        provider = self.providers.get(model)

        if provider is None:
            raise ValueError(f"Unsupported model: {model}")

        return provider(
            message,
            context,
            system_prompt=system_prompt,
        )


llm_router = LLMRouter()