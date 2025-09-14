from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.models.application import ApplicationCreate, ApplicationResponse
from app.services.application_service import application_service

router = APIRouter(prefix="/applications", tags=["applications"])


@router.post("/", response_model=ApplicationResponse)
def apply_to_job(application_data: ApplicationCreate):
    """Apply to a job"""
    application = application_service.create_application(application_data)
    if not application:
        raise HTTPException(status_code=404, detail="Job not found")

    return ApplicationResponse(
        message="Application submitted successfully", application=application
    )


@router.get("/", response_model=dict)
def get_applications(
    job_id: Optional[int] = Query(None, description="Filter by job ID"),
    email: Optional[str] = Query(None, description="Filter by email"),
):
    """Get applications with optional filters"""
    if job_id:
        applications = application_service.get_applications_by_job(job_id)
    elif email:
        applications = application_service.get_applications_by_email(email)
    else:
        applications = application_service.get_applications()

    return {"applications": applications}
