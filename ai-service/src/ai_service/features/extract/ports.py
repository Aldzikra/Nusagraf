from ai_service.features.extract.domain import PaperText, PaperTopics
from typing import Protocol

class PaperReader(Protocol):
    def find_unprocessed(self, limit: int) -> list[PaperText]: ...

class TopicWriter(Protocol):
    def save_topics(self, result: PaperTopics) -> None: ...