from ai_service.features.celah.domain import RankedGap
from ai_service.features.celah.insight_service import InsightService
from ai_service.features.celah.subtopics import MAX_ATTEMPTS

GAPS = [RankedGap(name="pestisida", alone=4204, both=35, both_all_time=80, score=44)]
GOOD = '{"insights": [{"title": "Pestisida", "topics": ["pestisida", "kopi"], "reason": "a", "direction": "b"}]}'


class FakeLLM:
    def __init__(self, answers: list[str]):
        self._answers = answers

    def complete(self, prompt: str, system: str = "") -> str:
        return self._answers.pop(0)


def test_explain_retries_and_drops_unknown_topics():
    insights = InsightService(FakeLLM(["", GOOD])).explain("stunting", GAPS)

    assert [insight.topics for insight in insights] == [("pestisida",)]


def test_explain_returns_empty_when_llm_keeps_failing():
    assert InsightService(FakeLLM([""] * MAX_ATTEMPTS)).explain("stunting", GAPS) == []