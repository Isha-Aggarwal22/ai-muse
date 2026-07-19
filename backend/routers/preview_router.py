from fastapi import APIRouter

from services.preview.preview_service import start_preview
from schemas.preview_schema import PreviewRequest

router = APIRouter(
    prefix="/preview",
    tags=["Preview"]
)

@router.post("/start")
def preview(request: PreviewRequest):

    try:
        return start_preview(request.model_dump())

    except Exception as e:
        logger.exception("Preview failed")

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )