from datetime import date

from ai_service.features.celah.insight_service import InsightService
from ai_service.features.celah.ranking import GapRankingService
from ai_service.features.celah.reports_service import GapReportService
from ai_service.features.celah.subtopics import SubTopicService

TERMS = '{"subtopics": [{"name": "hidroponik", "terms": ["hidroponik", "hydroponics"]}]}'
INSIGHT = '{"insights": [{"title": "Pertanian", "topics": ["hidroponik"], "reason": "a", "direction": "b"}]}'


class FakeTopics:
    def find_topics(self, workspace_id: str, main_topic: str, limit: int) -> list[str]:
        return ["hidroponik"]


class FakeTerms:
    def find(self, topic: str) -> list[str]:
        return [topic, "solar energy"]


class FakeCounter:
    def __init__(self) -> None:
        self.queries: list[str] = []

    def count(self, query: str, since: date | None = None) -> int:
        self.queries.append(query)
        return 5 if "AND" in query else 1000


class FakeLLM:
    def __init__(self, answers: list[str]) -> None:
        self._answers = answers

    def complete(self, prompt: str, system_prompt: str | None = None) -> str:
        return self._answers.pop(0)


def test_build_connects_topics_scores_and_insights():
    counter = FakeCounter()
    llm = FakeLLM([TERMS, INSIGHT])
    service = GapReportService(
        FakeTopics(), FakeTerms(), SubTopicService(llm), GapRankingService(counter), InsightService(llm)
    )

    report = service.build("ws-1", "energi surya")

    assert [gap.name for gap in report.gaps] == ["hidroponik"]
    assert [insight.title for insight in report.insights] == ["Pertanian"]
    assert '("hidroponik" OR "hydroponics") AND ("energi surya" OR "solar energy")' in counter.queries