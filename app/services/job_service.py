from typing import List, Optional

from app.models.job import Job, JobCreate, JobUpdate


class JobService:
    """Service for managing jobs"""

    def __init__(self):
        # Mock data - in real app this would be database operations
        self._jobs = [
            Job(id=1, title="Frontend Engineer", company="TechCorp"),
            Job(id=2, title="React Developer", company="StartupX"),
            Job(id=3, title="Fullstack Developer", company="Innovate Labs"),
        ]
        self._next_id = 4

    def search_jobs(self, query: str = "developer") -> List[Job]:
        """Search jobs by query"""
        # Simple search implementation - in real app would use database search
        if not query:
            return self._jobs

        query = query.lower()
        return [
            job
            for job in self._jobs
            if query in job.title.lower() or query in job.company.lower()
        ]

    def get_job(self, job_id: int) -> Optional[Job]:
        """Get job by ID"""
        return next((job for job in self._jobs if job.id == job_id), None)

    def create_job(self, job_data: JobCreate) -> Job:
        """Create a new job"""
        job = Job(id=self._next_id, **job_data.model_dump())
        self._jobs.append(job)
        self._next_id += 1
        return job

    def update_job(self, job_id: int, job_data: JobUpdate) -> Optional[Job]:
        """Update a job"""
        job = self.get_job(job_id)
        if not job:
            return None

        update_data = job_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(job, field, value)

        return job

    def delete_job(self, job_id: int) -> bool:
        """Delete a job"""
        job = self.get_job(job_id)
        if not job:
            return False

        self._jobs.remove(job)
        return True


job_service = JobService()
