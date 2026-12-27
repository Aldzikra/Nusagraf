from datetime import date
from ai_service.features.ingest.ports import GraphWriter, PaperSource


class EmptyQueryError(Exception): ...

class IngestService:
    def __init__(self, source: PaperSource, writer: GraphWriter) -> None:
        self._src = source
        self._writer = writer

    def run(self, query: str, limit: int, since: date | None = None) -> int:
        query = query.strip()
        if not query:
            raise EmptyQueryError()

        papers = self._src.find_paper(query=query,limit=limit, since=since)

        if not papers:
            return 0

        total = self._writer.save_papers(papers=papers)

        return total