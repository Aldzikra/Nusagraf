from ai_service.features.celah.domain import GapPaper, RelatedTopic
from ai_service.shared.graph.neo4j_client import Neo4jClient

COUNT_PAPERS = """
MATCH (p:Paper)-[:DISCUSSES]->(t:Topic {name: toLower($topic)})
RETURN count(p) AS total
"""

FIND_PAPERS = """
MATCH (p:Paper)-[:DISCUSSES]->(t:Topic {name: toLower($topic)})
RETURN p.id AS id, p.title AS title, p.year AS year,
       p.abstract AS abstract, p.doi AS doi, p.language AS language
ORDER BY coalesce(p.citedByCount, 0) DESC
LIMIT $limit
"""

FIND_RELATED_TOPICS = """
MATCH (:Topic {name: toLower($topic)})<-[:DISCUSSES]-(p:Paper)-[:DISCUSSES]->(other:Topic)
WITH other, count(p) AS paper_count
WHERE paper_count >= 2
RETURN other.name AS name, paper_count
ORDER BY paper_count DESC
LIMIT $limit
"""

class Neo4jGapReader:
    def __init__(self, client: Neo4jClient) -> None:
        self._client = client
        
    def count_papers(self, topic: str) -> int:
        rows = self._client.query(COUNT_PAPERS, {"topic": topic})
        return rows[0]["total"]
    
    def find_papers(self, topic: str, limit: int) -> list[GapPaper]:
        rows = self._client.query(FIND_PAPERS, {"topic": topic, "limit": limit})
        return [GapPaper(
            id=row["id"], 
            title=row["title"],
            year=row["year"],
            abstract=row["abstract"],
            doi=row["doi"],
            language=row["language"]) for row in rows]
        
    def find_related_topics(self, topic: str, limit: int) -> list[RelatedTopic]:
        rows = self._client.query(FIND_RELATED_TOPICS, {"topic": topic, "limit": limit})
        return [RelatedTopic(name=row["name"], paper_count=row["paper_count"]) for row in rows]