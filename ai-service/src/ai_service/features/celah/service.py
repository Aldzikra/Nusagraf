from ai_service.features.celah.prompt import build_gap_prompt, SYSTEM_PROMPT
from ai_service.features.celah.domain import GapResult
from ai_service.shared.llm.ports import LLMClient
from ai_service.features.celah.ports import GapReader

MAX_PAPERS = 15
MAX_RELATED_TOPICS = 100

class EmptyTopicError(Exception): ...
class TopicNotFoundError(Exception): ...

class CelahService:
    def __init__(self, reader: GapReader, llm: LLMClient) -> None:
        self._reader = reader
        self._llm = llm
        
    def find_gap(self, topic: str) -> GapResult:
        topic = topic.strip()
        if not topic:
            raise EmptyTopicError()
        
        paper_count = self._reader.count_papers(topic)
        if not paper_count:
            raise TopicNotFoundError()
        
        papers = self._reader.find_papers(topic, MAX_PAPERS)
        related_topics = self._reader.find_related_topics(topic, MAX_RELATED_TOPICS)
        analysis = self._llm.complete(build_gap_prompt(topic, paper_count, related_topics, papers), SYSTEM_PROMPT)
        
        return GapResult(
            topic=topic,
            paper_count=paper_count,
            related_topics=tuple(related_topics),
            papers=tuple(papers),
            analysis=analysis
        )