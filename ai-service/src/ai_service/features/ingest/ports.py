from datetime import date
from typing import Protocol

from ai_service.features.ingest.domain import Paper


class PaperSource(Protocol):
    def find_paper(self, query: str, limit: int, since: date) -> list[Paper]: ...

class GraphWriter(Protocol):
    def save_papers(self, papers: list[Paper]) -> int: ...
    def link_workspace(self, workspace_id: str, papers: list[Paper]) -> None: ...