from services.ai.llms.base_llm import BaseLLM
from services.gemini_service import get_gemini_response


class GeminiLLM(BaseLLM):

    def invoke(
        self,
        prompt: str,
    ) -> str:

        return get_gemini_response(
            message=prompt,
            context=[],
        )