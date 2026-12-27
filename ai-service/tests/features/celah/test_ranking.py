from datetime import date

from ai_service.features.celah.domain import SubTopic
from ai_service.features.celah.ranking import GapRankingService

SINCE = date(2023, 12, 27)


class FakeCounter:
    def count(self, query: str, since: date | None = None) -> int:
        if "AND" not in query:
            return 1000
        return 5 if "pestisida" in query else 500


def test_rank_puts_rare_combination_first():
    service = GapRankingService(FakeCounter())
    subs = [SubTopic("sanitasi", ("sanitasi",)), SubTopic("pestisida", ("pestisida",))]

    gaps = service.rank(["stunting"], subs, SINCE)

    assert [gap.name for gap in gaps] == ["pestisida", "sanitasi"]


def test_rank_returns_empty_without_subtopics():
    assert GapRankingService(FakeCounter()).rank(["stunting"], [], SINCE) == []