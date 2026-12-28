import json
from dataclasses import asdict

from ai_service.features.celah.domain import GapInsight, GapReport, RankedGap
from ai_service.shared.graph.neo4j_client import Neo4jClient

SAVE_REPORT = """
MATCH (w:Workspace {id: $id})
SET w.gapReport = $report, w.gapReportAt = datetime()
"""

GET_REPORT = """
MATCH (w:Workspace {id: $id})
WHERE w.gapReport IS NOT NULL
RETURN w.gapReport AS report
"""


class Neo4jReportStore:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client

    def save(self, workspace_id: str, report: GapReport) -> None:
        self._client.query(SAVE_REPORT, {"id": workspace_id, "report": _to_json(report)})

    def get(self, workspace_id: str) -> GapReport | None:
        rows = self._client.query(GET_REPORT, {"id": workspace_id})
        if not rows:
            return None
        return _from_json(rows[0]["report"])


def _to_json(report: GapReport) -> str:
    return json.dumps(asdict(report))


def _from_json(text: str) -> GapReport:
    data = json.loads(text)
    return GapReport(
        gaps=tuple(RankedGap(**gap) for gap in data["gaps"]),
        insights=tuple(
            GapInsight(**{**item, "topics": tuple(item["topics"])}) for item in data["insights"]
        ),
    )