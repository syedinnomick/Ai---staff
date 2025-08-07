from fastapi import APIRouter
from backend.services.scheduler import last_generated_schedule

router = APIRouter()

@router.get("/api/schedule/view")
def view_schedule():
    if not last_generated_schedule:
        return {"message": "No schedule generated yet"}
    return last_generated_schedule
