import logging
import time
from datetime import date

import httpx

logger = logging.getLogger(__name__)


class OpenAlexError(Exception): ...


class OpenAlexCounter:
    def __init__(self, api_key: str, base_url: str = "https://api.openalex.org", timeout: float = 60.0) -> None:
        self._api = api_key
        self._client = httpx.Client(base_url=base_url, timeout=timeout)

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
        for wait in (1, 2, 4, 8, 16):
            try:
                res = self._client.get("/works", params=params)
                if res.status_code != 429:
                    return res
            except httpx.TransportError as error:
                logger.warning("openalex connection failed: %s", type(error).__name__)
            time.sleep(wait)
        raise OpenAlexError("openalex unreachable or rate limited")