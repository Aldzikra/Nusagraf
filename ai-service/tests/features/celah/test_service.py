import pytest
from ai_service.features.celah.service import CelahService, EmptyTopicError, TopicNotFoundError
from ai_service.features.celah.domain import GapPaper, RelatedTopic


class FakeReader:
    def __init__(self, paper_count: int) -> None:
        self._paper_count = paper_count

    def count_papers(self, topic: str) -> int:
        return self._paper_count

    def find_papers(self, topic: str, limit: int) -> list[GapPaper]:
        return [GapPaper(id="W1", title="A")]

    def find_related_topics(self, topic: str, limit: int) -> list[RelatedTopic]:
        return [RelatedTopic(name="Test", paper_count=10)]


class FakeLLM:
    def complete(self, prompt: str, system_prompt: str | None = None) -> str:
        return "analisis palsu"
    
def test_find_gap_returns_analysis():
    service = CelahService(reader=FakeReader(paper_count=249), llm=FakeLLM())

    result = service.find_gap("  stunting ")

    assert result.topic == "stunting"
    assert result.paper_count == 249
    assert result.papers == (GapPaper(id="W1", title="A"),)
    assert result.analysis == "analisis palsu"
    
def test_find_gap_raises_when_topic_empty():
    service = CelahService(reader=FakeReader(paper_count=249), llm=FakeLLM())

    with pytest.raises(EmptyTopicError):
        service.find_gap("   ")


def test_find_gap_raises_when_topic_not_found():
    service = CelahService(reader=FakeReader(paper_count=0), llm=FakeLLM())

    with pytest.raises(TopicNotFoundError):
        service.find_gap("topik asal")