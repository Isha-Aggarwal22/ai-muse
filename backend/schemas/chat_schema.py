from pydantic import BaseModel


class ChatCreate(BaseModel):
    title: str
    model: str


class ChatResponse(BaseModel):
    id: int
    title: str
    model: str

class ChatUpdate(BaseModel):
    title: str

    class Config:
        from_attributes = True

class ConversationRequest(BaseModel):
    chat_id: int
    message: str
    model: str