from pydantic import BaseModel

class AskRequest(BaseModel):
    question: str
    workspace_id: str | None = None

class SourceResponse(BaseModel):
    id: str
    title: str
    year: int | None = None
    abstract: str | None = None
    doi: str | None = None

class AnswerResponse(BaseModel):
    text: str
    sources: tuple[SourceResponse, ...]