from fastapi import APIRouter
from app.api.v1.openai import router as openai_router

api_router = APIRouter()
api_router.include_router(openai_router)
