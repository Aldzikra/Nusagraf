from dataclasses import dataclass


@dataclass(frozen=True)
class PaperText:
    id: str
    title: str
    abstract: str

@dataclass(frozen=True)
class PaperTopics:
    paper_id: str
    topics: tuple[str, ...]