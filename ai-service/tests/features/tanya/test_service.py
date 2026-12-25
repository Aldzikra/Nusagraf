import pytest

from ai_service.features.tanya.domain import Source
from ai_service.features.tanya.service import (
    EmptyQuestionError,
    NoSourceError,
    TanyaService,
)

SOURCE = Source(id="W1", title="A")


class FakeReader:
    def __init__(self, sources: list[Source]) -> None:
        self._sources = sources

    def find_relevant(self, query: str, limit: int) -> list[Source]:
        return self._sources


class FakeLLM:
    def complete(self, prompt: str, system_prompt: str | None = None) -> str:
        return "jawaban palsu [1]"


def test_ask_returns_answer_with_sources():
    service = TanyaService(reader=FakeReader([SOURCE]), llm=FakeLLM())

    result = service.ask("  apa penyebab stunting? ")

    assert result.text == "jawaban palsu [1]"
    assert result.sources == (SOURCE,)


def test_ask_raises_when_question_empty():
    service = TanyaService(reader=FakeReader([SOURCE]), llm=FakeLLM())

    with pytest.raises(EmptyQuestionError):
        service.ask("   ")


def test_ask_raises_when_no_source():
    service = TanyaService(reader=FakeReader([]), llm=FakeLLM())
    
    with pytest.raises(NoSourceError):
        service.ask("  apa penyebab stunting? ")