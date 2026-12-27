from ai_service.shared.openalex.query import any_of
from datetime import date, timedelta

from ai_service.features.workspace.domain import WorkspaceResult
from ai_service.features.workspace.ports import PaperIngestor, TopicExtractor, TermFinder

MAX_PAPERS = 100
MAX_AGE = timedelta(days=3 * 365)


class EmptyTopicError(Exception): ...


class WorkspaceService:
    def __init__(self, terms: TermFinder, ingestor: PaperIngestor, extractor: TopicExtractor) -> None:
        self._terms = terms
        self._ingestor = ingestor
        self._extractor = extractor

    def prepare(self, workspace_id: str, topic: str) -> WorkspaceResult:
        topic = topic.strip()
        if not topic:
            raise EmptyTopicError()

        terms = self._terms.find(topic)
        since = date.today() - MAX_AGE
        papers = self._ingestor.run(any_of(terms), MAX_PAPERS, since, workspace_id)
        extracted = self._extractor.run(MAX_PAPERS, workspace_id)

        return WorkspaceResult(papers=papers, extracted=extracted)