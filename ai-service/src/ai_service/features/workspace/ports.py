from datetime import date
from typing import Protocol


class PaperIngestor(Protocol):
    def run(self, query: str, limit: int, since: date | None = None, workspace_id: str | None = None) -> int: ...

class TopicExtractor(Protocol):
    def run(self, limit: int, workspace_id: str | None = None) -> int: ...
    
class TermFinder(Protocol):
    def find(self, topic: str) -> list[str]: ...