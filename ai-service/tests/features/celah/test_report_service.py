from datetime import date
import pytest

from ai_service.features.celah.domain import GapReport

from ai_service.features.celah.insight_service import InsightService
from ai_service.features.celah.ranking import GapRankingService
from ai_service.features.celah.report_service import GapReportService, ReportNotFoundError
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


class FakeStore:
    def __init__(self) -> None:
        self.reports: dict[str, GapReport] = {}

    def save(self, workspace_id: str, report: GapReport) -> None:
        self.reports[workspace_id] = report

    def get(self, workspace_id: str) -> GapReport | None:
        return self.reports.get(workspace_id)


def make_service(counter: FakeCounter) -> GapReportService:
    llm = FakeLLM([TERMS, INSIGHT])
    return GapReportService(
        FakeTopics(), FakeTerms(), SubTopicService(llm), GapRankingService(counter), InsightService(llm), FakeStore()
    )


def test_build_connects_topics_scores_and_insights():
    counter = FakeCounter()

    report = make_service(counter).build("ws-1", "energi surya")

    assert [gap.name for gap in report.gaps] == ["hidroponik"]
    assert [insight.title for insight in report.insights] == ["Pertanian"]
    assert '("hidroponik" OR "hydroponics") AND ("energi surya" OR "solar energy")' in counter.queries


def test_run_saves_report_for_later():
    service = make_service(FakeCounter())

    service.run("ws-1", "energi surya")

    assert [gap.name for gap in service.get("ws-1").gaps] == ["hidroponik"]


def test_get_raises_when_report_not_ready():
    with pytest.raises(ReportNotFoundError):
        make_service(FakeCounter()).get("ws-1")