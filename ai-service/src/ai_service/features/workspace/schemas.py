from pydantic import BaseModel


class CreateWorkspaceRequest(BaseModel):
    id: str
    topic: str


class WorkspaceProgressResponse(BaseModel):
    status: str
    papers: int
    extracted: int