from services.ai.llms.base_llm import BaseLLM


class ClaudeLLM(BaseLLM):

    def invoke(
        self,
        prompt: str,
    ) -> str:

        raise NotImplementedError(
            "Claude integration is not implemented yet."
        )