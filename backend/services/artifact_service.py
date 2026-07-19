from sqlalchemy.orm import Session

from models.artifact import Artifact


def save_artifact(
    db: Session,
    chat_id: int,
    artifact_type: str,
    title: str,
    content: str,
    message_id: int | None = None,
):

    artifact = Artifact(
        chat_id=chat_id,
        message_id=message_id,
        type=artifact_type,
        title=title,
        content=content,
    )

    db.add(artifact)
    db.commit()
    db.refresh(artifact)

    return artifact

def get_chat_artifacts(
    db: Session,
    chat_id: int,
):
    return (
        db.query(Artifact)
        .filter(
            Artifact.chat_id == chat_id
        )
        .all()
    )