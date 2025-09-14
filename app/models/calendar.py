from typing import Optional

from pydantic import BaseModel

from .job import Job


class CalendarBase(BaseModel):
    """Base calendar model"""

    job_id: int
    time: Optional[str] = None  # Will be enhanced with proper datetime later


class CalendarEntry(CalendarBase):
    """Calendar entry with job details"""

    job: Job


class CalendarCreate(CalendarBase):
    """Calendar creation model"""

    pass


class CalendarResponse(BaseModel):
    """Calendar response model"""

    message: str
    calendar: CalendarEntry
