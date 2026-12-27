from datetime import date
from typing import Any

import httpx

from ai_service.features.ingest.domain import Author, Paper

class OpenAlexError(Exception): ...

class OpenAlexSource:
    def __init__(self, api_key: str, base_url: str = "https://api.openalex.org", timeout: float = 30.0) -> None:
        self._api_key = api_key
        self._base_url = base_url 
        self._timeout = timeout 

    def find_paper(self, query: str, limit: int, since: date | None = None) -> list[Paper]:
        filters = ["institutions.country_code:id"]
        if since:
            filters.append(f"from_publication_date:{since.isoformat()}")

        params = {
            "search.title_abstract_keywords": query,
            "filter": ",".join(filters),
            "per_page": min(limit, 100),
            "api_key": self._api_key
        }

        papers = []
        page = 1

        with httpx.Client(timeout=self._timeout) as client:
            while len(papers) < limit:
                res = client.get(f"{self._base_url}/works", params={**params, "page":page})
                if res.status_code != 200:
                    raise OpenAlexError(f"Openalex error: {res.status_code}")

                works = res.json()["results"]
                if not works:
                    break
                papers.extend([_to_paper(work) for work in works])
                page += 1
        
        return papers[:limit]

def _short_id(url: str) -> str:
    return url.split("/")[-1]

def _rebuild_abstract(index: dict[str, list[int]] | None) -> str | None:
    if not index:
        return None
    
    pairs = []
    for word, positions in index.items():
        for position in positions:
            pairs.append((position, word))

    pairs.sort()

    return " ".join(word for _, word in pairs)

def _to_paper(work: dict[str, Any]) -> Paper:
    return Paper(
        id= _short_id(work["id"]),
        title= work["title"],
        year= work.get("publication_year"),
        abstract= _rebuild_abstract(work.get("abstract_inverted_index")),
        doi= work.get("doi"),
        cited_by_count= work["cited_by_count"],
        language= work.get("language"),
        authors=tuple(
            Author(id=_short_id(item["author"]["id"]), name=item["author"]["display_name"])
            for item in work["authorships"]
            if item["author"]["id"]
        )
    )