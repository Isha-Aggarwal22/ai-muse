from pydantic import BaseModel


class TaskContext(BaseModel):

    # Original User Request
    user_message: str

    # What the user wants
    task: str | None = None

    # Platform
    platform: str |None = None

    # Framework
    framework: str | None = None

    # Existing Project?
    modify_existing: bool = False

    # AI Decisions
    needs_clarification: bool = False

    preview_required: bool = False

    artifact_required: bool = False

    # Models
    selected_model: str | None = None

    execution_model: str | None = None