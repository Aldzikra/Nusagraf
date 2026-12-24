from ai_service.shared.graph.neo4j_client import Neo4jClient
from typing import Any
from ai_service.features.ingest.domain import Paper

SAVE_PAPERS = """
UNWIND $rows AS row
MERGE (p:Paper {id: row.id})
SET p += row
RETURN count(p) AS total
"""

class Neo4jGraphWriter:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client
    
    def save_papers(self, papers: list[Paper]) -> int:
        rows = [_to_row(paper) for paper in papers]
        result = self._client.query(SAVE_PAPERS, {"rows": rows})
        return result[0]["total"]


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