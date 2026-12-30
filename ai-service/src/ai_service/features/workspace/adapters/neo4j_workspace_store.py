from ai_service.features.workspace.domain import WorkspaceProgress
from ai_service.shared.graph.neo4j_client import Neo4jClient

SET_STATUS = """
MERGE (w:Workspace {id: $id})
SET w.status = $status
"""

GET_PROGRESS = """
MATCH (w:Workspace {id: $id})
OPTIONAL MATCH (w)-[:CONTAINS]->(p:Paper)
WITH w, p, EXISTS { MATCH (p)-[:DISCUSSES]->(:Topic) } AS done
RETURN w.status AS status, count(p) AS papers, count(CASE WHEN done THEN 1 END) AS extracted
"""

FAIL_UNFINISHED = """
MATCH (w:Workspace)
WHERE w.status IN ["preparing", "analyzing"]
SET w.status = "failed"
RETURN count(w) AS total
"""

class Neo4jWorkspaceStore:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client

    def set_status(self, workspace_id: str, status: str) -> None:
        self._client.query(SET_STATUS, {"id": workspace_id, "status": status})

    def get_progress(self, workspace_id: str) -> WorkspaceProgress | None:
        rows = self._client.query(GET_PROGRESS, {"id": workspace_id})
        if not rows:
            return None
        row = rows[0]
        return WorkspaceProgress(
            status=row["status"],
            papers=row["papers"],
            extracted=row["extracted"],
        )
    
    def fail_unfinished(self) -> int:
            rows = self._client.query(FAIL_UNFINISHED)
            return rows[0]["total"]