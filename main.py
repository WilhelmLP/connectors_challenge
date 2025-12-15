"""
FastAPI application entry point.
"""

from fastapi import FastAPI

from app.api.routes import router


def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application.

    Returns:
        FastAPI: Configured application instance.
    """
    app = FastAPI(
        title="Nuclear Outages API",
        description="API for accessing nuclear outage data stored in Delta Lake",
        version="1.0.0",
    )

    app.include_router(router)

    return app


app = create_app()
