from pydantic import BaseModel

class GapPaperResponse(BaseModel):
    id: str
    title: str
    year: int | None = None
    abstract: str | None = None
    doi: str | None = None
    language: str | None = None
    
class RelatedTopicsResponse(BaseModel):
    name: str
    paper_count: int

class GapResultResponse(BaseModel):
    topic: str
    paper_count: int
    papers: tuple[GapPaperResponse, ...]
    related_topics: tuple[RelatedTopicsResponse, ...]
    analysis: str
