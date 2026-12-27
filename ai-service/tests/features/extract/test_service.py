from ai_service.features.extract.domain import PaperText, PaperTopics
from ai_service.features.extract.service import ExtractService

class FakeReader:
    def __init__(self, papers: list[PaperText]) -> None:
        self._papers = papers
        self.workspace_id: str | None = None

    def find_unprocessed(self, limit: int, workspace_id: str | None = None) -> list[PaperText]:
        self.workspace_id = workspace_id
        return self._papers

    def find_topic_names(self, limit: int) -> list[str]:
        return ["stunting"]
    

class FakeLLM:
    def complete(self, prompt: str, system_prompt: str | None = None) -> str:
        return '{"topics": ["Stunting", "gizi balita"]}'


class FakeWriter:
    def __init__(self) -> None:
        self.saved = []

    def save_topics(self, result: PaperTopics) -> None:
        self.saved.append(result)


def test_run_saves_topics_for_each_paper():
    papers = [PaperText(id="W1", title="A", abstract="a"), PaperText(id="W2", title="B", abstract="b")]
    writer = FakeWriter()
    service = ExtractService(reader=FakeReader(papers), llm=FakeLLM(), writer=writer)

    done = service.run(10)

    assert done == 2
    assert writer.saved[0] == PaperTopics(paper_id="W1", topics=("stunting", "gizi balita"))


class FlakyLLM:
    def __init__(self) -> None:
        self._answers = ["maaf, saya tidak bisa", '{"topics": ["stunting"]}']

    def complete(self, prompt: str, system_prompt: str | None = None) -> str:
        return self._answers.pop(0)


def test_run_skips_paper_when_llm_answer_is_invalid():
    papers = [PaperText(id="W1", title="A", abstract="a"), PaperText(id="W2", title="B", abstract="b")]
    writer = FakeWriter()
    service = ExtractService(reader=FakeReader(papers), llm=FlakyLLM(), writer=writer)

    done = service.run(10)

    assert done == 1
    assert writer.saved == [PaperTopics(paper_id="W2", topics=("stunting",))]
    
def test_run_only_reads_papers_from_workspace():
    reader = FakeReader([])

    ExtractService(reader=reader, llm=FakeLLM(), writer=FakeWriter()).run(10, "ws-1")

    assert reader.workspace_id == "ws-1"