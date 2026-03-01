from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class TriggerRequest(BaseModel):
    description: str = "automation trigger stub"

@router.post("/trigger")
def trigger_automation(request: TriggerRequest):
    return {
        "automation_id": "auto_stub",
        "status": "accepted"
    }

@router.get("/status/{automation_id}")
def automation_status(automation_id: str):
    return {
        "automation_id": automation_id,
        "status": "stub"
    }
