from ai_service.features.celah.insight_service import InsightService
from ai_service.features.celah.ranking import GapRankingService
from ai_service.features.celah.subtopics import SubTopicService
from ai_service.features.celah.ports import TermFinder, WorkspaceTopicReader
from ai_service.features.celah.ports import WorkspaceTopicReader
from ai_service.features.celah.domain import GapReport
from datetime import date, timedelta


MAX_TOPICS = 120
TOP_GAPS = 15
MAX_AGE = timedelta(days=3 * 365)

class GapReportService:
    def __init__(
        self,
        topics: WorkspaceTopicReader,
        terms: TermFinder,
        subtopics: SubTopicService,
        ranking: GapRankingService,
        insights: InsightService
    ) -> None:
        self._topics = topics
        self._terms = terms
        self._subtopics = subtopics
        self._ranking = ranking
        self._insights = insights
        
    def build(self, workspace_id: str, topic: str) -> GapReport:
        since = date.today() - MAX_AGE
        names = self._topics.find_topics(workspace_id, topic, MAX_TOPICS)
        subtopics = self._subtopics.build(names, topic)
        main_terms = self._terms.find(topic)
        gaps = self._ranking.rank(main_terms, subtopics, since)
        insights = self._insights.explain(topic, gaps[:TOP_GAPS])
        
        return GapReport(gaps=tuple(gaps), insights=tuple(insights))