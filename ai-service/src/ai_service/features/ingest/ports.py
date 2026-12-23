from ai_service.features.ingest.domain import Paper 

from typing import Protocol

class PaperSource(Protocol):
    def find_paper(self, query: str, limit: int) -> list[Paper]: ...

class GraphWriter(Protocol):
    def save_papers(self, papers: list[Paper]) -> int: ...