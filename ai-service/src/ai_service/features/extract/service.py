import logging

from ai_service.features.extract.domain import PaperTopics
from ai_service.features.extract.ports import PaperReader, TopicWriter
from ai_service.features.extract.prompt import (
    SYSTEM_PROMPT,
    build_paper_prompt,
    parse_topics,
)
from ai_service.shared.llm.ports import LLMClient

logger = logging.getLogger(__name__)

class ExtractService:
    def __init__(self, reader: PaperReader, llm: LLMClient, writer: TopicWriter) -> None:
        self._reader = reader
        self._llm = llm
        self._writer = writer

    def run(self, limit: int, workspace_id: str | None = None) -> int:
        papers = self._reader.find_unprocessed(limit, workspace_id)
        done = 0

        for paper in papers:
            known_topics = self._reader.find_topic_names(100)
            try:
                answer = self._llm.complete(build_paper_prompt(paper, known_topics), SYSTEM_PROMPT)
                topics = parse_topics(answer)
            except Exception:
                logger.exception("failed to extract paper topics: %s", paper.id)
                continue

            self._writer.save_topics(PaperTopics(paper_id=paper.id, topics=topics))
            done += 1

        return done