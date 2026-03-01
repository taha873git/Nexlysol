from fastapi import APIRouter
from app.api.v1.erp import router as erp_router

api_router = APIRouter()
api_router.include_router(erp_router)
