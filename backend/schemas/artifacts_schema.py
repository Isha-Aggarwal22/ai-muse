from pydantic import BaseModel


class ArtifactCreate(BaseModel):
    chat_id: int
    type: str
    title: str
    content: dict


class ArtifactResponse(BaseModel):
    id: int
    chat_id: int
    type: str
    title: str
    content: dict

    class Config:
        from_attributes = True