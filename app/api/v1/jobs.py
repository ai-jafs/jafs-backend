from typing import List

from fastapi import APIRouter, HTTPException, Query

from app.models.job import Job, JobCreate, JobUpdate
from app.services.job_service import job_service

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/search", response_model=dict)
def search_jobs(query: str = Query("developer", description="Search query for jobs")):
    """Search for jobs"""
    jobs = job_service.search_jobs(query)
    return {"jobs": jobs}


@router.get("/", response_model=List[Job])
def get_all_jobs():
    """Get all jobs"""
    return job_service.search_jobs("")


@router.get("/{job_id}", response_model=Job)
def get_job(job_id: int):
    """Get a specific job by ID"""
    job = job_service.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.post("/", response_model=Job)
def create_job(job_data: JobCreate):
    """Create a new job"""
    return job_service.create_job(job_data)


@router.put("/{job_id}", response_model=Job)
def update_job(job_id: int, job_data: JobUpdate):
    """Update a job"""
    job = job_service.update_job(job_id, job_data)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.delete("/{job_id}")
def delete_job(job_id: int):
    """Delete a job"""
    success = job_service.delete_job(job_id)
    if not success:
        raise HTTPException(status_code=404, detail="Job not found")
    return {"message": "Job deleted successfully"}
