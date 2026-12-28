from ai_service.features.celah.adapters.neo4j_report_store import Neo4jReportStore
from ai_service.features.celah.insight_service import InsightService
from ai_service.features.celah.ranking import GapRankingService
from ai_service.features.celah.adapters.openalex_counter import OpenAlexCounter
from ai_service.features.celah.subtopics import SubTopicService
from ai_service.features.celah.report_service import GapReportService
from ai_service.features.extract.service import ExtractService
from ai_service.features.ingest.adapters.neo4j_writer import Neo4jGraphWriter
from ai_service.features.ingest.adapters.openalex import OpenAlexSource
from ai_service.features.ingest.service import IngestService
from ai_service.features.workspace.terms import TermService
from ai_service.features.workspace.adapters.neo4j_workspace_store import Neo4jWorkspaceStore
from ai_service.features.extract.adapters.neo4j_topic_store import Neo4jTopicStore
from ai_service.features.workspace.service import WorkspaceService
from ai_service.features.tanya.adapters.neo4j_source_reader import Neo4jSourceReader
from ai_service.features.tanya.service import TanyaService
from ai_service.features.celah.service import CelahService
from ai_service.features.celah.adapters.neo4j_workspace_topics import Neo4jWorkspaceTopics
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

@lru_cache
def get_workspace_service() -> WorkspaceService:
    client = get_neo4j_client()
    llm = get_llm_client()
    topics = Neo4jTopicStore(client)
    return WorkspaceService(
        store=Neo4jWorkspaceStore(client),
        terms=TermService(llm),
        ingestor=IngestService(OpenAlexSource(get_settings().openalex_api_key), Neo4jGraphWriter(client)),
        extractor=ExtractService(topics, llm, topics),
        reporter=get_gap_report_service(),
    )

@lru_cache
def get_gap_report_service() -> GapReportService:
    client = get_neo4j_client()
    llm = get_llm_client()
    return GapReportService(
        topics=Neo4jWorkspaceTopics(client),
        terms=TermService(llm),
        subtopics=SubTopicService(llm),
        ranking=GapRankingService(OpenAlexCounter(get_settings().openalex_api_key)),
        insights=InsightService(llm),
        store=Neo4jReportStore(client),
    )