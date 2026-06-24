from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.dependencies import get_db
from models.artifact import Artifact
from schemas.artifacts_schema import (
  ArtifactCreate,
   ArtifactResponse
)

router = APIRouter(
    prefix="/artifacts",
    tags=["Artifacts"]
)
@router.post(
    "/",
    response_model=ArtifactResponse
)
def create_artifact(
    artifact: ArtifactCreate,
    db: Session = Depends(get_db)
):

    new_artifact = Artifact(
        chat_id=artifact.chat_id,
        type=artifact.type,
        title=artifact.title,
        content=artifact.content
    )

    db.add(new_artifact)
    db.commit()
    db.refresh(new_artifact)

    return new_artifacts

@router.get(
    "/chat/{chat_id}",
    response_model=list[ArtifactResponse]
)
def get_artifacts(
    chat_id: int,
    db: Session = Depends(get_db)
):

    return (
        db.query(Artifact)
        .filter(
            Artifact.chat_id == chat_id
        )
        .all()
    )