from fastapi import FastAPI
from ai_service.features.celah.router import router as celah_router
from ai_service.features.tanya.router import router as tanya_router
from ai_service.features.workspace.router import router as workspace_router

app = FastAPI(title="Nusagraf AI Service")
app.include_router(celah_router)
app.include_router(tanya_router)
app.include_router(workspace_router)

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}