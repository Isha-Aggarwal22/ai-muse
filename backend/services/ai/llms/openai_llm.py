from services.ai.llms.base_llm import BaseLLM
from services.openai_service import get_openai_response


class OpenAILLM(BaseLLM):

    def invoke(
        self,
        prompt: str,
    ) -> str:

        return get_openai_response(
            message=prompt,
            context=[],
        )