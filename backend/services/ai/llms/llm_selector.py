from services.ai.llms.gemini_llm import GeminiLLM
from services.ai.llms.openai_llm import OpenAILLM
from services.ai.llms.claude_llm import ClaudeLLM


class LLMSelector:

    @staticmethod
    def get_llm(
        selected_model: str,
        task: str,
    ):

        # Generation Tasks
        if task in [
            "generate_ui",
            "generate_api",
            "generate_html",
        ]:

            # Future:
            # Decide best model automatically

            return OpenAILLM()

        # Normal Conversation

        if selected_model == "gemini":
            return GeminiLLM()

        if selected_model == "claude":
            return ClaudeLLM()

        return OpenAILLM()