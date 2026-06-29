from pydantic import BaseModel


class ArtifactResponse(BaseModel):
    id: int
    title: str
    type: str
    content: dict

    class Config:
        from_attributes = True


class MessageCreate(BaseModel):
    chat_id: int
    role: str
    content: str


class MessageResponse(BaseModel):
    id: int
    chat_id: int
    role: str
    content: str

    artifact: ArtifactResponse | None = None

    class Config:
        from_attributes = True