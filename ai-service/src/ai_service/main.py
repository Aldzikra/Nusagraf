from fastapi import FastAPI
from ai_service.features.celah.router import router as celah_router
from ai_service.features.tanya.router import router as tanya_router
from ai_service.features.workspace.router import router as workspace_router
from contextlib import asynccontextmanager
from ai_service.core.dependencies import get_workspace_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    get_workspace_service().recover()
    yield

app = FastAPI(title="Nusagraf AI Service", lifespan=lifespan)

app.include_router(celah_router)
app.include_router(tanya_router)
app.include_router(workspace_router)

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}