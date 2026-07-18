from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from services.artifact_service import save_artifact
from database.dependencies import get_db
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

    return save_artifact(
        db=db,
        chat_id=artifact.chat_id,
        message_id=None,
        artifact_type=artifact.type,
        title=artifact.title,
        content=artifact.content,
    )

@router.get(
    "/chat/{chat_id}",
    response_model=list[ArtifactResponse]
)
def get_artifacts(
    chat_id: int,
    db: Session = Depends(get_db)
):

    return get_chat_artifacts(
    db,
    chat_id,
)