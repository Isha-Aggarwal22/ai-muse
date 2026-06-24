from pydantic import BaseModel


class ApiEndpoint(BaseModel):
    name: str
    method: str
    path: str


class ApiArtifact(BaseModel):
    type: str
    title: str
    apis: list[ApiEndpoint]