from fastapi import APIRouter
from app.api.v1.provisioning import router as provisioning_router

api_router = APIRouter()
api_router.include_router(provisioning_router)
