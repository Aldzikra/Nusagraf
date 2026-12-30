from datetime import date

import pytest

from ai_service.features.workspace.domain import WorkspaceProgress, WorkspaceResult
from ai_service.features.workspace.service import EmptyTopicError, WorkspaceNotFoundError, WorkspaceService


class FakeStore:
    def __init__(self) -> None:
        self.statuses: list[str] = []

    def set_status(self, workspace_id: str, status: str) -> None:
        self.statuses.append(status)

    def get_progress(self, workspace_id: str) -> WorkspaceProgress | None:
        return None
    
    def fail_unfinished(self) -> int:
        self.statuses.append("failed")
        return 1


class FakeTerms:
    def find(self, topic: str) -> list[str]:
        return [topic, "stunted"]


class FakeIngestor:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str | None]] = []

    def run(self, query: str, limit: int, since: date | None = None, workspace_id: str | None = None) -> int:
        assert since is not None
        self.calls.append((query, workspace_id))
        return 5


class BrokenIngestor:
    def run(self, query: str, limit: int, since: date | None = None, workspace_id: str | None = None) -> int:
        raise RuntimeError("openalex down")


class FakeExtractor:
    def __init__(self) -> None:
        self.calls: list[str | None] = []

    def run(self, limit: int, workspace_id: str | None = None) -> int:
        self.calls.append(workspace_id)
        return 4


class FakeReporter:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str]] = []

    def run(self, workspace_id: str, topic: str) -> None:
        self.calls.append((workspace_id, topic))


class BrokenReporter:
    def run(self, workspace_id: str, topic: str) -> None:
        raise RuntimeError("quota habis")


def test_prepare_ingests_extracts_then_reports():
    store, ingestor, extractor, reporter = FakeStore(), FakeIngestor(), FakeExtractor(), FakeReporter()

    result = WorkspaceService(store, FakeTerms(), ingestor, extractor, reporter).prepare("ws-1", " stunting ")

    assert result == WorkspaceResult(papers=5, extracted=4)
    assert ingestor.calls == [('("stunting" OR "stunted")', "ws-1")]
    assert extractor.calls == ["ws-1"]
    assert reporter.calls == [("ws-1", "stunting")]
    assert store.statuses == ["preparing", "analyzing", "ready"]


def test_prepare_stays_ready_when_report_fails():
    store = FakeStore()

    WorkspaceService(store, FakeTerms(), FakeIngestor(), FakeExtractor(), BrokenReporter()).prepare("ws-1", "stunting")

    assert store.statuses == ["preparing", "analyzing", "ready"]


def test_prepare_marks_failed_when_ingest_breaks():
    store = FakeStore()

    with pytest.raises(RuntimeError):
        WorkspaceService(store, FakeTerms(), BrokenIngestor(), FakeExtractor(), FakeReporter()).prepare("ws-1", "stunting")

    assert store.statuses == ["preparing", "failed"]


def test_prepare_raises_when_topic_empty():
    with pytest.raises(EmptyTopicError):
        WorkspaceService(FakeStore(), FakeTerms(), FakeIngestor(), FakeExtractor(), FakeReporter()).prepare("ws-1", "  ")


def test_progress_raises_when_workspace_not_found():
    with pytest.raises(WorkspaceNotFoundError):
        WorkspaceService(FakeStore(), FakeTerms(), FakeIngestor(), FakeExtractor(), FakeReporter()).progress("ws-1")
        
def test_recover_fails_interrupted_workspaces():
    store = FakeStore()

    WorkspaceService(store, FakeTerms(), FakeIngestor(), FakeExtractor(), FakeReporter()).recover()

    assert store.statuses == ["failed"]