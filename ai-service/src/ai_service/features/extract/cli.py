import argparse

from ai_service.core.dependencies import get_llm_client, get_neo4j_client
from ai_service.features.extract.adapters.neo4j_topic_store import Neo4jTopicStore
from ai_service.features.extract.service import ExtractService


def main() -> None:
    parser = argparse.ArgumentParser(description="Ekstrak topik paper memakai LLM")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()

    client = get_neo4j_client()
    try:
        store = Neo4jTopicStore(client)
        llm = get_llm_client()
        service = ExtractService(reader=store, llm=llm, writer=store )
        done = service.run(args.limit)
        print(f"selesai {done} paper")
    finally:
        client.close()

if __name__ == "__main__":
    main()