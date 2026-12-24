from typing import Protocol

from ai_service.features.extract.domain import PaperText, PaperTopics


class PaperReader(Protocol):
    def find_unprocessed(self, limit: int) -> list[PaperText]: ...

class TopicWriter(Protocol):
    def save_topics(self, result: PaperTopics) -> None: ...