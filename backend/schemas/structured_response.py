from pydantic import BaseModel


class ApiEndpoint(BaseModel):
    name: str
    method: str
    path: str
    description: str


class ApiDesignResponse(BaseModel):
    type: str
    title: str
    apis: list[ApiEndpoint]