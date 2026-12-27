from datetime import date

import pytest

from ai_service.features.workspace.domain import WorkspaceResult
from ai_service.features.workspace.service import EmptyTopicError, WorkspaceService


class FakeIngestor:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str | None]] = []

    def run(self, query: str, limit: int, since: date | None = None, workspace_id: str | None = None) -> int:
        assert since is not None
        self.calls.append((query, workspace_id))
        return 5


class FakeExtractor:
    def __init__(self) -> None:
        self.calls: list[str | None] = []

    def run(self, limit: int, workspace_id: str | None = None) -> int:
        self.calls.append(workspace_id)
        return 4
    
class FakeTerms:
    def find(self, topic: str) -> list[str]:
        return [topic, "stunted"]


def test_prepare_ingests_then_extracts_for_workspace():
    ingestor, extractor = FakeIngestor(), FakeExtractor()

    result = WorkspaceService(ingestor, extractor).prepare("ws-1", " stunting ")

    assert result == WorkspaceResult(papers=5, extracted=4)
    assert ingestor.calls == [("stunting", "ws-1")]
    assert extractor.calls == ["ws-1"]


def test_prepare_raises_when_topic_empty():
    with pytest.raises(EmptyTopicError):
        WorkspaceService(FakeIngestor(), FakeExtractor()).prepare("ws-1", "  ")
        
def test_prepare_ingests_then_extracts_for_workspace():
    ingestor, extractor = FakeIngestor(), FakeExtractor()

    result = WorkspaceService(FakeTerms(), ingestor, extractor).prepare("ws-1", " stunting ")

    assert result == WorkspaceResult(papers=5, extracted=4)
    assert ingestor.calls == [('("stunting" OR "stunted")', "ws-1")]
    assert extractor.calls == ["ws-1"]


def test_prepare_raises_when_topic_empty():
    with pytest.raises(EmptyTopicError):
        WorkspaceService(FakeTerms(), FakeIngestor(), FakeExtractor()).prepare("ws-1", "  ")