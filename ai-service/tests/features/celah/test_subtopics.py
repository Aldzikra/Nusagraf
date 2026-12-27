import pytest

from ai_service.features.celah.subtopics import SubTopicError, SubTopicService, MAX_ATTEMPTS

GOOD = '{"subtopics": [{"name": "pestisida", "terms": ["pestisida", "pesticide"]}]}'


class FakeLLM:
    def __init__(self, answers: list[str]):
        self._answers = answers

    def complete(self, prompt: str, system: str = "") -> str:
        return self._answers.pop(0)


def test_build_retries_when_answer_is_empty():
    service = SubTopicService(FakeLLM(["", GOOD]))

    subtopics = service.build(["pestisida"])

    assert [sub.name for sub in subtopics] == ["pestisida"]


def test_build_raises_after_three_empty_answers():
    service = SubTopicService(FakeLLM([""] * MAX_ATTEMPTS))

    with pytest.raises(SubTopicError):
        service.build(["pestisida"])