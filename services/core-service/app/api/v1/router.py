from fastapi import APIRouter

api_router = APIRouter()

@api_router.get("/placeholder")
def placeholder_endpoint():
    return {"message": "v1 placeholder"}
