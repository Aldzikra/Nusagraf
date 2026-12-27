import logging
from dataclasses import replace

from ai_service.features.celah.domain import GapInsight, RankedGap
from ai_service.features.celah.insights import INSIGHT_SYSTEM_PROMPT, build_insight_prompt, parse_insights
from ai_service.features.celah.subtopics import MAX_ATTEMPTS
from ai_service.shared.llm.ports import LLMClient

logger = logging.getLogger(__name__)


class InsightService:
    def __init__(self, llm: LLMClient) -> None:
        self._llm = llm

    def explain(self, topic: str, gaps: list[RankedGap]) -> list[GapInsight]:
        if not gaps:
            return []
        prompt = build_insight_prompt(topic, gaps)
        for attempt in range(1, MAX_ATTEMPTS + 1):
            answer = self._llm.complete(prompt, INSIGHT_SYSTEM_PROMPT) or ""
            insights = self._keep_known(parse_insights(answer), gaps)
            if insights:
                return insights
            logger.warning("no insights from llm, attempt %d", attempt)
        return []

    def _keep_known(self, insights: list[GapInsight], gaps: list[RankedGap]) -> list[GapInsight]:
        known = {gap.name for gap in gaps}
        result = []
        for insight in insights:
            topics = tuple(name for name in insight.topics if name in known)
            if topics:
                result.append(replace(insight, topics=topics))
        return result