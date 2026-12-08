"""Vercel serverless entry point — exposes the existing FastAPI app under /api."""

from fastapi import FastAPI

from app.main import app as fastapi_app

app = FastAPI(
    title=fastapi_app.title,
    description=fastapi_app.description,
    version=fastapi_app.version,
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)
app.mount("/api", fastapi_app)
app.mount("/", fastapi_app)
