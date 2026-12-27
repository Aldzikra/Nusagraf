from ai_service.shared.llm.ports import LLMClient
import logging

from ai_service.features.celah.domain import SubTopic
from ai_service.features.celah.terms import TERMS_SYSTEM_PROMPT, build_terms_prompt, parse_terms

logger = logging.getLogger(__name__)

MAX_ATTEMPTS = 5

class SubTopicError(Exception):
    pass


class SubTopicService:
    def __init__(self, llm: LLMClient):
        self._llm = llm

    def build(self, names: list[str], main_topic: str = "") -> list[SubTopic]:
        if not names:
            return []
        prompt = build_terms_prompt(names, main_topic)
        for attempt in range(1, MAX_ATTEMPTS + 1):
            answer = self._llm.complete(prompt, TERMS_SYSTEM_PROMPT) or ""
            subtopics = parse_terms(answer)
            if subtopics:
                return subtopics
            logger.warning("no subtopics from llm, attempt %d", attempt)
        raise SubTopicError("llm returned no subtopics")