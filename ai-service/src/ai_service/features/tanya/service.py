from ai_service.features.tanya.domain import Answer
from ai_service.features.tanya.ports import SourceReader
from ai_service.features.tanya.prompt import SYSTEM_PROMPT, build_question_prompt
from ai_service.shared.llm.ports import LLMClient

MAX_SOURCES = 5


class EmptyQuestionError(Exception): ...
class NoSourceError(Exception): ...


class TanyaService:
    def __init__(self, reader: SourceReader, llm: LLMClient) -> None:
        self._reader = reader
        self._llm = llm

    def ask(self, question: str) -> Answer:
        question = question.strip()
        if not question:
            raise EmptyQuestionError()

        sources = self._reader.find_relevant(question, MAX_SOURCES)
        if not sources:
            raise NoSourceError()

        text = self._llm.complete(build_question_prompt(question, sources), SYSTEM_PROMPT)

        return Answer(text=text, sources=tuple(sources))