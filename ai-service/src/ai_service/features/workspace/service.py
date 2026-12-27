from datetime import date, timedelta

from ai_service.features.workspace.domain import WorkspaceResult
from ai_service.features.workspace.ports import PaperIngestor, TopicExtractor

MAX_PAPERS = 100
MAX_AGE = timedelta(days=3 * 365)


class EmptyTopicError(Exception): ...


class WorkspaceService:
    def __init__(self, ingestor: PaperIngestor, extractor: TopicExtractor) -> None:
        self._ingestor = ingestor
        self._extractor = extractor

    def prepare(self, workspace_id: str, topic: str) -> WorkspaceResult:
        topic = topic.strip()
        if not topic:
            raise EmptyTopicError()

        since = date.today() - MAX_AGE
        papers = self._ingestor.run(topic, MAX_PAPERS, since, workspace_id)
        extracted = self._extractor.run(MAX_PAPERS, workspace_id)

        return WorkspaceResult(papers=papers, extracted=extracted)