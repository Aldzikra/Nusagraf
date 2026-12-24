from ai_service.features.extract.domain import PaperText, PaperTopics
from ai_service.shared.graph.neo4j_client import Neo4jClient

FIND_UNPROCESSED = """
MATCH (p:Paper)
WHERE p.abstract IS NOT NULL
  AND NOT (p)-[:DISCUSSES]->(:Topic)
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

class Neo4jTopicStore:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client

    def find_unprocessed(self, limit: int) -> list[PaperText]:
        rows = self._client.query(FIND_UNPROCESSED, {"limit": limit})
        return [PaperText(id=row["id"], title=row["title"], abstract=row["abstract"]) for row in rows]

    def save_topics(self, result: PaperTopics) -> None:
        self._client.query(SAVE_TOPICS, {"paperId": result.paper_id, "topics": result.topics})