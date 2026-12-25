import re

from ai_service.features.tanya.domain import Source
from ai_service.shared.graph.neo4j_client import Neo4jClient

FIND_RELEVANT = """
CALL db.index.fulltext.queryNodes("paper_text", $query)
YIELD node, score
RETURN node.id AS id, node.title AS title, node.year AS year,
       node.abstract AS abstract, node.doi AS doi
ORDER BY score DESC
LIMIT $limit
"""


def _clean_query(text: str) -> str:
    return re.sub(r"[^\w\s]", " ", text).lower().strip()


class Neo4jSourceReader:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client

    def find_relevant(self, query: str, limit: int) -> list[Source]:
        cleaned = _clean_query(query)
        if not cleaned:
            return []

        rows = self._client.query(FIND_RELEVANT, {"query": cleaned, "limit": limit})
        return [Source(row["id"], row["title"], row["year"], row["abstract"], row["doi"]) for row in rows]