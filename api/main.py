"""Sandy AI — Content Creation Team API.

Run locally:
    uvicorn main:app --reload --port 8000

OpenAPI docs: /docs
"""
from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import get_settings
from routes.agents import router as agents_router

settings = get_settings()

app = FastAPI(
    title="Sandy AI — Content Creation Team API",
    description=(
        "7-agent content creation system: Channel Analyst, Trend Scout, Script "
        "Writer, Thumbnail Designer, Video Editor, Daily Reporter, Shorts Agent."
    ),
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agents_router)


@app.get("/")
def root() -> dict:
    return {
        "service": "sandy-ai-content-team",
        "agents": [
            "channel-analyst",
            "trend-scout",
            "script-writer",
            "thumbnail-designer",
            "video-editor",
            "daily-reporter",
            "shorts-agent",
        ],
        "docs": "/docs",
    }
