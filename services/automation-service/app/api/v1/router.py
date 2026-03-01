from fastapi import APIRouter
from app.api.v1.automation import router as automation_router

api_router = APIRouter()
api_router.include_router(automation_router)
