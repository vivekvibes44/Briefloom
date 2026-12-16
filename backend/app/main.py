import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text

from app.core.config import settings
from app.core.logging_config import configure_logging
from app.db.session import engine

configure_logging()
logger = logging.getLogger("briefloom")

app = FastAPI(
    title=settings.app_name,
    description="Local-first AI research assistant",
    version=settings.app_version,
    debug=settings.debug,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "application": settings.app_name,
        "version": settings.app_version,
    }


@app.get("/api/v1/health/ready")
async def readiness_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ready",
            "database": "connected",
        }
    except Exception as exc:
        logger.error(
            "Database readiness check failed: %s",
            type(exc).__name__,
        )
        return JSONResponse(
            status_code=503,
            content={
                "status": "not_ready",
                "database": "unavailable",
            },
        )


@app.exception_handler(Exception)
async def unexpected_exception_handler(
    request: Request,
    exc: Exception,
):
    logger.error(
        "Unhandled application exception: %s",
        type(exc).__name__,
    )

    return JSONResponse(
        status_code=500,
        content={"detail": "An unexpected application error occurred."},
    )
