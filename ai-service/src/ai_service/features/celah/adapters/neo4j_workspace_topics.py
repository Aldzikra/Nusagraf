from ai_service.shared.graph.neo4j_client import Neo4jClient

FIND_TOPICS = """
MATCH (:Workspace {id: $workspaceId})-[:CONTAINS]->(p:Paper)-[:DISCUSSES]->(t:Topic)
WHERE t.name <> toLower($mainTopic)
RETURN t.name AS name, count(p) AS total
ORDER BY total DESC, name
LIMIT $limit
"""


class Neo4jWorkspaceTopics:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client

    def find_topics(self, workspace_id: str, main_topic: str, limit: int) -> list[str]:
        rows = self._client.query(FIND_TOPICS, {
            "workspaceId": workspace_id,
            "mainTopic": main_topic,
            "limit": limit,
        })
        return [row["name"] for row in rows]