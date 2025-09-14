from pydantic import BaseModel, EmailStr

from .job import Job


class ApplicationBase(BaseModel):
    """Base application model"""

    job_id: int
    name: str
    email: EmailStr


class Application(ApplicationBase):
    """Application model with job details"""

    job: Job


class ApplicationCreate(ApplicationBase):
    """Application creation model"""

    pass


class ApplicationResponse(BaseModel):
    """Application response model"""

    message: str
    application: Application
