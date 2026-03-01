from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class ProvisionRequest(BaseModel):
    description: str = "provision request stub"

@router.post("/provision")
def provision(request: ProvisionRequest):
    return {
        "job_id": "prov_stub",
        "status": "queued"
    }

@router.get("/status/{job_id}")
def provision_status(job_id: str):
    return {
        "job_id": job_id,
        "status": "stub"
    }
