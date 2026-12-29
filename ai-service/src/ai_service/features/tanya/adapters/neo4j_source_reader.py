import re

from ai_service.features.tanya.domain import Source
from ai_service.shared.graph.neo4j_client import Neo4jClient

FIND_RELEVANT = """
CALL db.index.fulltext.queryNodes("paper_text", $query)
YIELD node, score
WHERE $workspaceId IS NULL
   OR EXISTS { MATCH (:Workspace {id: $workspaceId})-[:CONTAINS]->(node) }
RETURN node.id AS id, node.title AS title, node.year AS year,
       node.abstract AS abstract, node.doi AS doi
ORDER BY score DESC
LIMIT $limit
"""

MAX_TOPIC_PAPERS = 50

FIND_BY_TOPIC = """
MATCH (t:Topic)
WHERE (" " + $query + " ") CONTAINS (" " + t.name + " ")
  AND COUNT { (t)<-[:DISCUSSES]-() } <= $max_topic_papers
MATCH (t)<-[:DISCUSSES]-(p:Paper)
WHERE $workspaceId IS NULL
   OR EXISTS { MATCH (:Workspace {id: $workspaceId})-[:CONTAINS]->(p) }
WITH p, count(t) AS matched
RETURN p.id AS id, p.title AS title, p.year AS year,
       p.abstract AS abstract, p.doi AS doi
ORDER BY matched DESC, coalesce(p.citedByCount, 0) DESC
LIMIT $limit
"""


def _clean_query(text: str) -> str:
    return re.sub(r"[^\w\s]", " ", text).lower().strip()


class Neo4jSourceReader:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client

    def find_relevant(self, query: str, limit: int, workspace_id: str | None = None) -> list[Source]:
        cleaned = _clean_query(query)
        if not cleaned:
            return []

        rows = self._client.query(FIND_RELEVANT, {"query": cleaned, "limit": limit, "workspaceId": workspace_id})
        return [Source(row["id"], row["title"], row["year"], row["abstract"], row["doi"]) for row in rows]
    
    def find_by_topic(self, query: str, limit: int, workspace_id: str | None = None) -> list[Source]:
        rows = self._client.query(FIND_BY_TOPIC, {
            "query": _clean_query(query),
            "max_topic_papers": MAX_TOPIC_PAPERS,
            "limit": limit,
            "workspaceId": workspace_id
        })
        
        return [Source(id=row["id"], title=row["title"], year=row["year"], abstract=row["abstract"], doi=row["doi"]) for row in rows]
    