from fastapi import APIRouter

from services.preview_service import start_preview
from schemas.preview_schema import PreviewRequest

router = APIRouter(
    prefix="/preview",
    tags=["Preview"]
)

@router.post("/start")
def preview(request: PreviewRequest):

    return start_preview(
        request.model_dump()
    )