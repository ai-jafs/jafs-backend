#!/usr/bin/env python3
"""
JAFS Backend - Main Entry Point

This is the main entry point for the Job Application and Follow-up System (JAFS).
The application has been restructured for better maintainability and scalability.

To run the application:
    uvicorn main:app --reload

For production:
    uvicorn main:app --host 0.0.0.0 --port 8000
"""

from app.main import app

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, log_level="info")
