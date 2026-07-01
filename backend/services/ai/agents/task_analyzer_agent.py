from services.ai.agents.base_agent import BaseAgent
from services.ai.models.task_context import TaskContext
from services.ai.prompts.task_prompt import TASK_ANALYZER_PROMPT


class TaskAnalyzerAgent(BaseAgent):

    def run(
        self,
        message: str,
        llm,
    ) -> TaskContext:

        prompt = TASK_ANALYZER_PROMPT.format(
            message=message
        )

        response = llm.invoke(prompt)

        print(response)

        return TaskContext(
            user_message=message
        )