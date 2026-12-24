from typing import Protocol

from ai_service.features.ingest.domain import Paper


class PaperSource(Protocol):
    def find_paper(self, query: str, limit: int) -> list[Paper]: ...

class GraphWriter(Protocol):
    def save_papers(self, papers: list[Paper]) -> int: ...