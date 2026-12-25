from dataclasses import dataclass

@dataclass(frozen=True)
class Source: 
    id: str
    title: str
    year: int | None = None
    abstract: str | None = None
    doi: str | None = None
        
@dataclass(frozen=True)
class Answer:
    text: str
    sources: tuple[Source, ...]