from typing import List

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""

    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "JAFS - Job Application and Follow-up System"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "A system for managing job applications and follow-ups"

    # CORS Settings
    BACKEND_CORS_ORIGINS: List[str] = ["*"]

    # Environment
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()
