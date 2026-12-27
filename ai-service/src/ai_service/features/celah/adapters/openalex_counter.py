import time
from datetime import date

import httpx


class OpenAlexError(Exception): ...


class OpenAlexCounter:
    def __init__(self, api_key: str, base_url: str = "https://api.openalex.org", timeout: float = 60.0) -> None:
        self._api = api_key
        self._baseUrl = base_url
        self._timeout = timeout

    def count(self, query: str, since: date | None = None) -> int:
        filters = ["institutions.country_code:id"]
        if since:
            filters.append(f"from_publication_date:{since.isoformat()}")

        res = self._get({
            "search.title_abstract_keywords.exact": query,
            "filter": ",".join(filters),
            "per_page": 1,
            "api_key": self._api,
        })

        if res.status_code != 200:
            raise OpenAlexError(f"Openalex error: {res.status_code} - {res.reason_phrase}")

        return res.json()["meta"]["count"]

    def _get(self, params: dict[str, str | int]) -> httpx.Response:
        for wait in (1, 2, 4, 8):
            res = httpx.get(f"{self._baseUrl}/works", timeout=self._timeout, params=params)
            if res.status_code != 429:
                return res
            time.sleep(wait)
        return res