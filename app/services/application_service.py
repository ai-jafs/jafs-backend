from typing import List, Optional

from app.models.application import Application, ApplicationCreate
from app.services.job_service import job_service


class ApplicationService:
    """Service for managing job applications"""

    def __init__(self):
        # Mock data - in real app this would be database operations
        self._applications: List[Application] = []

    def create_application(
        self, application_data: ApplicationCreate
    ) -> Optional[Application]:
        """Create a new job application"""
        # Verify job exists
        job = job_service.get_job(application_data.job_id)
        if not job:
            return None

        application = Application(job=job, **application_data.model_dump())
        self._applications.append(application)
        return application

    def get_applications(self) -> List[Application]:
        """Get all applications"""
        return self._applications

    def get_applications_by_job(self, job_id: int) -> List[Application]:
        """Get applications for a specific job"""
        return [app for app in self._applications if app.job_id == job_id]

    def get_applications_by_email(self, email: str) -> List[Application]:
        """Get applications by email"""
        return [app for app in self._applications if app.email == email]


application_service = ApplicationService()
