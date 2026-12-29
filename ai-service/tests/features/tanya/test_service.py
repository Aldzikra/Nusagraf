import pytest

from ai_service.features.tanya.domain import Source
from ai_service.features.tanya.service import (
    EmptyQuestionError,
    NoSourceError,
    TanyaService,
)

SOURCE = Source(id="W1", title="A")


class FakeReader:
    def __init__(self, sources: list[Source], by_topic: list[Source]) -> None:
        self._sources = sources
        self._by_topic = by_topic
        self.workspaces: list[str | None] = []

    def find_relevant(self, query: str, limit: int, workspace_id: str | None = None) -> list[Source]:
        self.workspaces.append(workspace_id)
        return self._sources

    def find_by_topic(self, query: str, limit: int, workspace_id: str | None = None) -> list[Source]:
        self.workspaces.append(workspace_id)
        return self._by_topic

class FakeLLM:
    def complete(self, prompt: str, system_prompt: str | None = None) -> str:
        return "jawaban palsu [1]"


def test_ask_returns_answer_with_sources():
    service = TanyaService(reader=FakeReader([SOURCE], []), llm=FakeLLM())

    result = service.ask("  apa penyebab stunting? ")

    assert result.text == "jawaban palsu [1]"
    assert result.sources == (SOURCE,)


def test_ask_raises_when_question_empty():
    service = TanyaService(reader=FakeReader([SOURCE], []), llm=FakeLLM())

    with pytest.raises(EmptyQuestionError):
        service.ask("   ")


def test_ask_raises_when_no_source():
    service = TanyaService(reader=FakeReader([], []), llm=FakeLLM())
    
    with pytest.raises(NoSourceError):
        service.ask("  apa penyebab stunting? ")
        
def test_ask_merges_sources_without_duplicates():
    other = Source(id="W2", title="B")
    service = TanyaService(
        reader=FakeReader(sources=[SOURCE, other], by_topic=[other]),
        llm=FakeLLM(),
    )

    result = service.ask("apa penyebab stunting?")

    assert result.sources == (other, SOURCE)
    
def test_ask_searches_only_inside_workspace():
    reader = FakeReader([SOURCE], [])

    TanyaService(reader=reader, llm=FakeLLM()).ask("apa penyebab stunting?", "ws-1")

    assert reader.workspaces == ["ws-1", "ws-1"]