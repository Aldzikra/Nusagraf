from dataclasses import dataclass


@dataclass(frozen=True)
class Author:
    id: str 
    name: str

@dataclass(frozen=True)
class Paper:
    id: str
    title: str
    year: int | None = None
    abstract: str | None = None
    language: str | None = None
    doi: str | None = None
    cited_by_count: int = 0 
    authors: tuple[Author, ...] = ()