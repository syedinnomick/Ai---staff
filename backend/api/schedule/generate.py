from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from backend.services.scheduler import generate_schedule

router = APIRouter()

class StaffInput(BaseModel):
    staff_id: str
    name: str

class ScheduleRequest(BaseModel):
    staff_list: List[StaffInput]
    shift_types: List[str]
    days: int

@router.post("/generate")
def generate(payload: ScheduleRequest):
    try:
        staff_names = [s.name for s in payload.staff_list]
        schedule = generate_schedule(
            staff_list=staff_names,
            shift_types=payload.shift_types,
            days=payload.days
        )
        return {"status": "success", "generated_schedule": schedule}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
