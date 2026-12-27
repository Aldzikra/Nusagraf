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

@dataclass(frozen=True)
class SubTopic:
    name: str
    terms: tuple[str, ...]
    
@dataclass(frozen=True)
class RankedGap:
    name: str
    alone: int
    both: int
    both_all_time: int
    score: int
    
@dataclass(frozen=True)
class GapInsight:
    title: str
    topics: tuple[str, ...]
    reason: str
    direction: str
    
@dataclass(frozen=True)
class GapReport:
    gaps: tuple[RankedGap, ...]
    insights: tuple[GapInsight, ...]