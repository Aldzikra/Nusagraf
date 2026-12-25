from dataclasses import dataclass

@dataclass(frozen=True)
class GapPaper:
    id: str
    title: str
    year: int | None = None
    abstract: str | None = None
    doi: str | None = None
    language: str | None = None

@dataclass(frozen=True)
class RelatedTopic:
    name: str
    paper_count: int

@dataclass(frozen=True)
class GapResult:
    topic: str
    paper_count: int
    papers: tuple[GapPaper, ...]
    related_topics: tuple[RelatedTopic, ...]
    analysis: str
