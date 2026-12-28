from ai_service.features.extract.domain import PaperText, PaperTopics
from ai_service.shared.graph.neo4j_client import Neo4jClient

FIND_UNPROCESSED = """
MATCH (p:Paper)
WHERE p.abstract IS NOT NULL
  AND NOT (p)-[:DISCUSSES]->(:Topic)
  AND ($workspaceId IS NULL OR EXISTS { MATCH (:Workspace {id: $workspaceId})-[:CONTAINS]->(p) })
RETURN p.id AS id, p.title AS title, p.abstract AS abstract
ORDER BY p.citedByCount DESC
LIMIT $limit
"""

SAVE_TOPICS = """
MATCH (p:Paper {id: $paperId})
UNWIND $topics AS name
MERGE (t:Topic {name: name})
MERGE (p)-[:DISCUSSES]->(t)
"""

FIND_TOPIC_NAMES = """
MATCH (t:Topic)<-[:DISCUSSES]-(p:Paper)
RETURN t.name AS name, count(p) AS total
ORDER BY total DESC
LIMIT $limit
"""

class Neo4jTopicStore:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client

    def find_unprocessed(self, limit: int, workspace_id: str | None = None) -> list[PaperText]:
        rows = self._client.query(FIND_UNPROCESSED, {"limit": limit, "workspaceId": workspace_id})
        return [PaperText(id=row["id"], title=row["title"], abstract=row["abstract"]) for row in rows]

    def save_topics(self, result: PaperTopics) -> None:
        self._client.query(SAVE_TOPICS, {"paperId": result.paper_id, "topics": result.topics})
    
    def find_topic_names(self, limit: int) -> list[str]:
        rows = self._client.query(FIND_TOPIC_NAMES, {"limit": limit})
        return [row["name"] for row in rows]