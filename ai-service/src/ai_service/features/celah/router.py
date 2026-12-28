from ai_service.features.celah.report_service import GapReportService, ReportNotFoundError
from ai_service.core.dependencies import get_celah_service, get_gap_report_service
from ai_service.features.celah.schemas import GapResultResponse
from ai_service.features.celah.domain import GapResult
from ai_service.features.celah.service import CelahService, EmptyTopicError, TopicNotFoundError
from ai_service.features.celah.domain import GapReport
from ai_service.features.celah.schemas import GapReportRes
from fastapi import APIRouter, Depends, HTTPException

router = APIRouter(prefix="/celah", tags=["celah"])

@router.get("", response_model=GapResultResponse)
def find_gap(topic: str, service: CelahService = Depends(get_celah_service)) -> GapResult:
    try:
        return service.find_gap(topic)
    except EmptyTopicError:
        raise HTTPException(status_code=400, detail="Topik tidak boleh kosong")
    except TopicNotFoundError:
        raise HTTPException(status_code=404, detail="Topik tidak ada")
    
@router.get("/workspaces/{workspace_id}", response_model=GapReportRes)
def get_report(workspace_id: str, service: GapReportService = Depends(get_gap_report_service)) -> GapReport:
    try:
        return service.get(workspace_id)
    except ReportNotFoundError:
        raise HTTPException(status_code=404, detail="Laporan celah belum tersedia")