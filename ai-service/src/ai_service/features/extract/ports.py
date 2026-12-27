from typing import Protocol
from ai_service.features.extract.domain import PaperText, PaperTopics


class PaperReader(Protocol):
    def find_unprocessed(self, limit: int, workspace_id: str | None = None) -> list[PaperText]: ...
    def find_topic_names(self, limit: int) -> list[str]: ...

class TopicWriter(Protocol):
    def save_topics(self, result: PaperTopics) -> None: ...
    