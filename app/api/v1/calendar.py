from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.models.calendar import CalendarCreate, CalendarResponse
from app.services.calendar_service import calendar_service

router = APIRouter(prefix="/calendar", tags=["calendar"])


@router.post("/", response_model=CalendarResponse)
def schedule_interview(calendar_data: CalendarCreate):
    """Schedule an interview"""
    entry = calendar_service.schedule_interview(calendar_data)
    if not entry:
        raise HTTPException(status_code=404, detail="Job not found")

    return CalendarResponse(message="Interview scheduled successfully", calendar=entry)


@router.get("/", response_model=dict)
def get_calendar(job_id: Optional[int] = Query(None, description="Filter by job ID")):
    """Get calendar entries with optional filters"""
    if job_id:
        calendar_entries = calendar_service.get_calendar_by_job(job_id)
    else:
        calendar_entries = calendar_service.get_calendar()

    return {"calendar": calendar_entries}


@router.delete("/{job_id}")
def cancel_interview(job_id: int):
    """Cancel an interview"""
    success = calendar_service.cancel_interview(job_id)
    if not success:
        raise HTTPException(status_code=404, detail="Interview not found")
    return {"message": "Interview cancelled successfully"}
