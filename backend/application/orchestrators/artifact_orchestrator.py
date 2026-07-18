from services.artifact_service import save_artifact
from services.title_service import generate_chat_title


class ArtifactOrchestrator:

    def __init__(self, db):
        self.db = db

    def save(
        self,
        chat_id: int,
        message_id: int,
        artifact_type: str,
        prompt: str,
        model: str,
        project: dict,
    ):

        artifact_title = generate_chat_title(
            prompt,
            model,
        )

        save_artifact(
            db=self.db,
            chat_id=chat_id,
            message_id=message_id,
            artifact_type=artifact_type,
            title=artifact_title,
            content=project,
        )

        return {
            "id": message_id,
            "title": artifact_title,
            "type": artifact_type,
            "content": project,
        }