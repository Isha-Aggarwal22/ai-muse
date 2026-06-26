from pydantic import BaseModel


class PreviewRequest(BaseModel):
    framework: str
    files: dict[str, str]