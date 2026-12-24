import argparse

from ai_service.core.config import get_settings
from ai_service.core.dependencies import get_neo4j_client
from ai_service.features.ingest.adapters.neo4j_writer import Neo4jGraphWriter
from ai_service.features.ingest.adapters.openalex import OpenAlexSource
from ai_service.features.ingest.service import IngestService


def main() -> None:
    parser = argparse.ArgumentParser(description="Ambil paper dari OpenAlex ke Neo4j")
    parser.add_argument("--query", required=True)
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()

    client = get_neo4j_client()
    try:
        source = OpenAlexSource(api_key=get_settings().openalex_api_key)
        writer = Neo4jGraphWriter(client)
        service = IngestService(source=source, writer=writer)
        total = service.run(args.query, args.limit)
        print(f"Tersimpan {total} paper")
    finally:
        client.close()


if __name__ == "__main__":
    main()