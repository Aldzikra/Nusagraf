from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException

from ai_service.core.dependencies import get_workspace_service
from ai_service.features.workspace.domain import WorkspaceProgress
from ai_service.features.workspace.schemas import CreateWorkspaceRequest, WorkspaceProgressResponse
from ai_service.features.workspace.service import WorkspaceNotFoundError, WorkspaceService

router = APIRouter(prefix="/workspaces", tags=["workspaces"])


@router.post("", status_code=202)
def create(
    body: CreateWorkspaceRequest,
    background: BackgroundTasks,
    service: WorkspaceService = Depends(get_workspace_service),
) -> dict[str, str]:
    if not body.topic.strip():
        raise HTTPException(status_code=400, detail="Topik tidak boleh kosong")
    background.add_task(service.prepare, body.id, body.topic)
    return {"id": body.id, "status": "preparing"}


@router.get("/{workspace_id}", response_model=WorkspaceProgressResponse)
def progress(workspace_id: str, service: WorkspaceService = Depends(get_workspace_service)) -> WorkspaceProgress:
    try:
        return service.progress(workspace_id)
    except WorkspaceNotFoundError:
        raise HTTPException(status_code=404, detail="Workspace tidak ditemukan")