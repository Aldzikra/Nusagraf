import logging
from ai_service.shared.openalex.query import any_of
from datetime import date, timedelta

from ai_service.features.workspace.domain import WorkspaceResult, WorkspaceProgress
from ai_service.features.workspace.ports import PaperIngestor, TopicExtractor, TermFinder, WorkspaceStore, GapReporter

MAX_PAPERS = 100
MAX_AGE = timedelta(days=3 * 365)

logger = logging.getLogger(__name__)

class EmptyTopicError(Exception): ...
class WorkspaceNotFoundError(Exception): ...

class WorkspaceService:
    def __init__(self, store: WorkspaceStore,terms: TermFinder, ingestor: PaperIngestor, extractor: TopicExtractor, reporter: GapReporter) -> None:
        self._store = store
        self._terms = terms
        self._ingestor = ingestor
        self._extractor = extractor
        self._reporter = reporter

    def prepare(self, workspace_id: str, topic: str) -> WorkspaceResult:
        topic = topic.strip()
        if not topic:
            raise EmptyTopicError()

        self._store.set_status(workspace_id, "preparing")
        try:
            terms = self._terms.find(topic)
            since = date.today() - MAX_AGE
            papers = self._ingestor.run(any_of(terms), MAX_PAPERS, since, workspace_id)
            extracted = self._extractor.run(MAX_PAPERS, workspace_id)
        except Exception:
            self._store.set_status(workspace_id, "failed")
            raise
        
        self._store.set_status(workspace_id, "analyzing")
        try:
            self._reporter.run(workspace_id, topic)
        except Exception:
            logger.exception("failed to build gap report: %s", workspace_id)
        self._store.set_status(workspace_id, "ready")

        return WorkspaceResult(papers=papers, extracted=extracted)
    
    def progress(self, workspace_id: str) -> WorkspaceProgress:
        progress = self._store.get_progress(workspace_id)
        
        if not progress:
            raise WorkspaceNotFoundError()
        
        return progress
    
    def recover(self) -> None:
        total = self._store.fail_unfinished()
        if total:
            logger.warning("marked %d interrupted workspaces as failed", total)