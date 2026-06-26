from pydantic import BaseModel


class PreviewRequest(BaseModel):
    framework: str
    app: str