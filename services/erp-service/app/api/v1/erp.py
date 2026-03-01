from fastapi import APIRouter

router = APIRouter()

@router.get("/companies")
def list_companies():
    return {"data": []}

@router.get("/users")
def list_users():
    return {"data": []}
