from fastapi import APIRouter

from app.api.v1 import applications, calendar, jobs

api_router = APIRouter()

api_router.include_router(jobs.router)
api_router.include_router(applications.router)
api_router.include_router(calendar.router)
