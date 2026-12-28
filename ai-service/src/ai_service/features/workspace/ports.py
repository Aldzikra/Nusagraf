from ai_service.features.workspace.domain import WorkspaceProgress
from datetime import date
from typing import Protocol


class PaperIngestor(Protocol):
    def run(self, query: str, limit: int, since: date | None = None, workspace_id: str | None = None) -> int: ...

class TopicExtractor(Protocol):
    def run(self, limit: int, workspace_id: str | None = None) -> int: ...
    
class TermFinder(Protocol):
    def find(self, topic: str) -> list[str]: ...
    
class WorkspaceStore(Protocol):
    def set_status(self, workspace_id: str, status: str) -> None: ...
    def get_progress(self, workspace_id: str) -> WorkspaceProgress | None: ...
    
class GapReporter(Protocol):
    def run(self, workspace_id: str, topic: str) -> None: ...