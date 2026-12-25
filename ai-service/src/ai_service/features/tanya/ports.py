from typing import Protocol
from ai_service.features.tanya.domain import Source

class SourceReader(Protocol):
    def find_relevant(self, query: str, limit: int) -> list[Source]: ...