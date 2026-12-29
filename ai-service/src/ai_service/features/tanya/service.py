from ai_service.features.tanya.domain import Answer
from ai_service.features.tanya.ports import SourceReader
from ai_service.features.tanya.prompt import SYSTEM_PROMPT, build_question_prompt
from ai_service.features.tanya.domain import Source
from ai_service.shared.llm.ports import LLMClient

MAX_SOURCES = 5


class EmptyQuestionError(Exception): ...
class NoSourceError(Exception): ...


def _merge(first: list[Source], second: list[Source]) -> list[Source]:
    merged = {source.id: source for source in first + second}
    return list(merged.values())

class TanyaService:
    def __init__(self, reader: SourceReader, llm: LLMClient) -> None:
        self._reader = reader
        self._llm = llm

    def ask(self, question: str, workspace_id: str | None = None) -> Answer:
        question = question.strip()
        if not question:
            raise EmptyQuestionError()

        by_topic = self._reader.find_by_topic(question, MAX_SOURCES, workspace_id)
        by_text = self._reader.find_relevant(question, MAX_SOURCES, workspace_id)
        sources = _merge(first=by_topic, second=by_text)
        if not sources:
            raise NoSourceError()

        text = self._llm.complete(build_question_prompt(question, sources), SYSTEM_PROMPT)

        return Answer(text=text, sources=tuple(sources))