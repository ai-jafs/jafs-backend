from typing import List, Optional

from app.models.calendar import CalendarCreate, CalendarEntry
from app.services.job_service import job_service


class CalendarService:
    """Service for managing calendar entries/interviews"""

    def __init__(self):
        # Mock data - in real app this would be database operations
        self._calendar: List[CalendarEntry] = []

    def schedule_interview(
        self, calendar_data: CalendarCreate
    ) -> Optional[CalendarEntry]:
        """Schedule an interview"""
        # Verify job exists
        job = job_service.get_job(calendar_data.job_id)
        if not job:
            return None

        # Set default time if not provided
        time = calendar_data.time or "Tue 3 PM"

        entry = CalendarEntry(job=job, job_id=calendar_data.job_id, time=time)
        self._calendar.append(entry)
        return entry

    def get_calendar(self) -> List[CalendarEntry]:
        """Get all calendar entries"""
        return self._calendar

    def get_calendar_by_job(self, job_id: int) -> List[CalendarEntry]:
        """Get calendar entries for a specific job"""
        return [entry for entry in self._calendar if entry.job_id == job_id]

    def cancel_interview(self, job_id: int) -> bool:
        """Cancel an interview"""
        entry = next((e for e in self._calendar if e.job_id == job_id), None)
        if not entry:
            return False

        self._calendar.remove(entry)
        return True


calendar_service = CalendarService()
