from ai_service.features.tanya.adapters.neo4j_source_reader import Neo4jSourceReader
from ai_service.features.tanya.service import TanyaService
from ai_service.features.celah.service import CelahService
from functools import lru_cache

from ai_service.core.config import get_settings
from ai_service.shared.graph.neo4j_client import Neo4jClient
from ai_service.shared.llm.openai_client import OpenAICompatClient
from ai_service.shared.llm.ports import LLMClient
from ai_service.features.celah.adapters.neo4j_gap_reader import Neo4jGapReader


@lru_cache
def get_neo4j_client() -> Neo4jClient:
    settings = get_settings()
    return Neo4jClient(
        neo4j_uri=settings.neo4j_uri,
        neo4j_user=settings.neo4j_user,
        neo4j_password=settings.neo4j_password,
        neo4j_db=settings.neo4j_database,
    )

@lru_cache
def get_llm_client() -> LLMClient:
    settings = get_settings()
    return OpenAICompatClient(
        base_url=settings.llm_base_url,
        api_key=settings.llm_api_key,
        model=settings.llm_model,
        timeout_seconds=settings.llm_timeout_seconds
    )
    
@lru_cache
def get_celah_service() -> CelahService:
    client = get_neo4j_client()
    reader = Neo4jGapReader(client)
    return CelahService(reader=reader, llm=get_llm_client())

@lru_cache
def get_tanya_service() -> TanyaService:
    client = get_neo4j_client()
    reader=Neo4jSourceReader(client)
    return TanyaService(reader=reader, llm=get_llm_client())