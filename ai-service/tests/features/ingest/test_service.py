from datetime import date
import pytest
from ai_service.features.ingest.service import IngestService, EmptyQueryError
from ai_service.features.ingest.domain import Paper

class FakeSource:
    def __init__(self, papers: list[Paper]) -> None:
        self._papers = papers

    def find_paper(self, query: str, limit: int, since: date | None = None) -> list[Paper]:
        return self._papers

class FakeWriter:
    def __init__(self) -> None:
        self.linked: list[tuple[str, int]] = []

    def save_papers(self, papers: list[Paper]) -> int:
        return len(papers)

    def link_workspace(self, workspace_id: str, papers: list[Paper]) -> None:
        self.linked.append((workspace_id, len(papers)))

def test_run_returns_saved_count():
    papers = [Paper(id="W1", title="A"), Paper(id="W2", title="B")]
    service = IngestService(source=FakeSource(papers=papers), writer=FakeWriter())

    total = service.run("stunting", 10)

    assert total == len(papers)

def test_run_returns_zero_when_no_papers():
    service = IngestService(source=FakeSource(papers=[]), writer=FakeWriter())

    total = service.run("fsdfasdf", 10)

    assert total == 0


def test_run_raises_when_query_empty():
    service = IngestService(source=FakeSource(papers=[]), writer=FakeWriter())

    with pytest.raises(EmptyQueryError):
        service.run("", 10)
        
def test_run_links_papers_to_workspace():
    writer = FakeWriter()
    papers = [Paper(id="W1", title="A"), Paper(id="W2", title="B")]

    IngestService(source=FakeSource(papers=papers), writer=writer).run("stunting", 10, workspace_id="ws-1")

    assert writer.linked == [("ws-1", 2)]