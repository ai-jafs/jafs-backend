from typing import Optional

from pydantic import BaseModel


class JobBase(BaseModel):
    """Base job model"""

    title: str
    company: str
    description: Optional[str] = None


class Job(JobBase):
    """Job model with ID"""

    id: int


class JobCreate(JobBase):
    """Job creation model"""

    pass


class JobUpdate(BaseModel):
    """Job update model - all fields optional"""

    title: Optional[str] = None
    company: Optional[str] = None
    description: Optional[str] = None
