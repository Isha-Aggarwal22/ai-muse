from fastapi import APIRouter, UploadFile, File, Form
import os
import shutil
from services.rag.loader import load_document
from services.rag.vector_store import vector_store

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)

UPLOAD_DIR = "storage/uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_document(
    chat_id: int = Form(...),
    file: UploadFile = File(...),
):

    filename = file.filename

    filepath = os.path.join(
        UPLOAD_DIR,
        f"{chat_id}_{filename}"
    )

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # --------- ADD FROM HERE ---------

    documents = load_document(filepath)

    for doc in documents:
        doc.metadata["chat_id"] = chat_id
        doc.metadata["filename"] = filename

    vector_store.add_documents(documents)

    # --------- END HERE ---------

    return {
        "success": True,
        "filename": filename,
        "path": filepath,
    }