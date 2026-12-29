from fastapi import APIRouter, Depends, HTTPException

from ai_service.core.dependencies import get_tanya_service
from ai_service.features.tanya.domain import Answer
from ai_service.features.tanya.schemas import AnswerResponse, AskRequest
from ai_service.features.tanya.service import (
    EmptyQuestionError,
    NoSourceError,
    TanyaService,
)

router = APIRouter(prefix="/tanya", tags=["tanya"])


@router.post("", response_model=AnswerResponse)
def ask(body: AskRequest, service: TanyaService = Depends(get_tanya_service)) -> Answer:
    try:
        return service.ask(body.question, body.workspace_id)
    except EmptyQuestionError:
        raise HTTPException(status_code=400, detail="Pertanyaan tidak boleh kosong")
    except NoSourceError:
        raise HTTPException(status_code=404, detail="Tidak ada paper yang relevan")