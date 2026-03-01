from fastapi import FastAPI
from app.api.v1.router import api_router
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

@app.get("/health")
def health_check():
    return {"ok": True}

app.include_router(api_router, prefix="/v1")
