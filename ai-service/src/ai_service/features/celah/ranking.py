from datetime import date

from ai_service.features.celah.domain import RankedGap, SubTopic
from ai_service.features.celah.ports import PaperCounter
from ai_service.shared.openalex.query import any_of, both_of
from ai_service.features.celah.scoring import gap_score


class GapRankingService:
    def __init__(self, counter: PaperCounter) -> None:
        self._counter = counter

    def rank(self, main_terms: list[str], subtopics: list[SubTopic], since: date) -> list[RankedGap]:
        if not subtopics:
            return []

        counts = []
        for sub in subtopics:
            terms = list(sub.terms)
            all_time = self._counter.count(both_of(terms, main_terms))
            if not all_time:
                continue
            alone = self._counter.count(any_of(terms), since)
            both = self._counter.count(both_of(terms, main_terms), since)
            counts.append((sub.name, alone, both, all_time))

        if not counts:
            return []

        max_alone = max(alone for _, alone, _, _ in counts)
        max_both = max(both for _, _, both, _ in counts)

        gaps = [
            RankedGap(name, alone, both, all_time, gap_score(alone, both, max_alone, max_both))
            for name, alone, both, all_time in counts
        ]
        return sorted(gaps, key=lambda gap: gap.score, reverse=True)