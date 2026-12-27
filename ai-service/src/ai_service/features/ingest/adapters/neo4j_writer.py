from typing import Any

from ai_service.features.ingest.domain import Paper
from ai_service.shared.graph.neo4j_client import Neo4jClient

SAVE_PAPERS = """
UNWIND $rows AS row
MERGE (p:Paper {id: row.id})
SET p += row
RETURN count(p) AS total
"""

SAVE_AUTHORS = """
UNWIND $rows AS row
MATCH (p:Paper {id: row.paperId})
MERGE (a:Author {id: row.id})
SET a.name = row.name
MERGE (a)-[:AUTHORED]->(p)
"""

LINK_WORKSPACE = """
MERGE (w:Workspace {id: $workspaceId})
WITH w
UNWIND $paperIds AS paperId
MATCH (p:Paper {id: paperId})
MERGE (w)-[:CONTAINS]->(p)
"""

class Neo4jGraphWriter:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client
    
    def save_papers(self, papers: list[Paper]) -> int:
        rows = [_to_row(paper) for paper in papers]
        result = self._client.query(SAVE_PAPERS, {"rows": rows})
        self._client.query(SAVE_AUTHORS, {"rows": _to_author_rows(papers)})
        return result[0]["total"]

    def link_workspace(self, workspace_id: str, papers: list[Paper]) -> None:
        self._client.query(LINK_WORKSPACE, {
            "workspaceId": workspace_id,
            "paperIds": [paper.id for paper in papers],
        })

def _to_row(paper: Paper) -> dict[str, Any]:
    return {
        "id": paper.id,
        "title": paper.title,
        "year": paper.year,
        "abstract": paper.abstract,
        "doi": paper.doi,
        "citedByCount": paper.cited_by_count,
        "language": paper.language
    }

def _to_author_rows(papers: list[Paper]) -> list[dict[str, Any]]:
    rows = []
    for paper in papers:
        for author in paper.authors:
            rows.append({"paperId": paper.id, "id":author.id, "name": author.name})

    return rows