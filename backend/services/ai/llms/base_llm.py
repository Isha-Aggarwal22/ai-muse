from abc import ABC, abstractmethod


class BaseLLM(ABC):

    @abstractmethod
    def invoke(
        self,
        prompt: str,
    ) -> str:
        """
        Send a prompt to the LLM
        and return the response.
        """
        pass