from ai_service.features.workspace.terms import MAX_ATTEMPTS, TermService


class FakeLLM:
    def __init__(self, answers: list[str]) -> None:
        self._answers = answers

    def complete(self, prompt: str, system_prompt: str | None = None) -> str:
        return self._answers.pop(0)


def test_find_keeps_topic_first_without_duplicates():
    llm = FakeLLM(["", '{"terms": ["Sampah Plastik", "plastic waste"]}'])

    assert TermService(llm).find("sampah plastik") == ["sampah plastik", "plastic waste"]


def test_find_falls_back_to_topic_when_llm_keeps_failing():
    assert TermService(FakeLLM([""] * MAX_ATTEMPTS)).find("sampah plastik") == ["sampah plastik"]