from fastapi import FastAPI
from ai_service.features.celah.router import router as celah_router

app = FastAPI(title="Nusagraf AI Service")
app.include_router(celah_router)

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}