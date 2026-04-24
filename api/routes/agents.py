"""REST surface for the 7-agent content team.

Kept deliberately flat so the frontend only needs one base URL and a handful of
endpoints. Each route delegates to the corresponding agent module.
"""
from __future__ import annotations

from typing import List

from fastapi import APIRouter, HTTPException

from agents import (
    channel_analyst,
    daily_reporter,
    script_writer,
    shorts_agent,
    thumbnail_designer,
    trend_scout,
    video_editor,
)
from models import (
    ChannelProfile,
    Competitor,
    DailyDigest,
    OutlierVideo,
    Script,
    ScriptRequest,
    ShortsClip,
    ShortsClipRequest,
    Thumbnail,
    ThumbnailRequest,
    VideoEditJob,
    VideoEditRequest,
)
from services.mock_data import MOCK_COMPETITORS

router = APIRouter(prefix="/api")


@router.get("/health")
def health() -> dict:
    return {"status": "ok"}


# ---- Agent 1: Channel Analyst -----------------------------------------------
@router.get("/channel", response_model=ChannelProfile, tags=["channel-analyst"])
def get_channel_profile() -> ChannelProfile:
    return channel_analyst.analyze_channel()


# ---- Agent 2: Trend Scout ---------------------------------------------------
@router.get("/trends/outliers", response_model=List[OutlierVideo], tags=["trend-scout"])
def get_outliers() -> List[OutlierVideo]:
    competitors = [c.channel_id for c in MOCK_COMPETITORS]
    results = trend_scout.find_outliers(competitors)
    results.extend(trend_scout.find_x_outliers())
    return results


# ---- Agent 3: Script Writer -------------------------------------------------
@router.post("/scripts", response_model=Script, tags=["script-writer"])
def create_script(req: ScriptRequest) -> Script:
    return script_writer.write_script(req)


# ---- Agent 4: Thumbnail Designer --------------------------------------------
@router.post("/thumbnails", response_model=Thumbnail, tags=["thumbnail-designer"])
def create_thumbnail(req: ThumbnailRequest) -> Thumbnail:
    return thumbnail_designer.design(req)


# ---- Agent 5: Video Editor --------------------------------------------------
@router.post("/videos/edit", response_model=VideoEditJob, tags=["video-editor"])
def edit_video(req: VideoEditRequest) -> VideoEditJob:
    return video_editor.edit(req)


# ---- Agent 6: Daily Reporter ------------------------------------------------
@router.get("/digest", response_model=DailyDigest, tags=["daily-reporter"])
def get_digest() -> DailyDigest:
    outliers = trend_scout.find_outliers([c.channel_id for c in MOCK_COMPETITORS])
    scripts: List[Script] = []
    if outliers:
        scripts.append(
            script_writer.write_script(
                ScriptRequest(
                    topic=outliers[0].topic,
                    reference_outlier_id=outliers[0].id,
                )
            )
        )
    thumbs: List[Thumbnail] = []
    if scripts:
        thumbs.append(
            thumbnail_designer.design(
                ThumbnailRequest(
                    topic=scripts[0].topic,
                    reference_thumbnail_url=outliers[0].thumbnail_url if outliers else None,
                )
            )
        )
    return daily_reporter.compile_digest(outliers, scripts, thumbs)


@router.post("/digest/email", tags=["daily-reporter"])
def send_digest_email() -> dict:
    digest = get_digest()
    sent = daily_reporter.send_email_digest(digest)
    if not sent:
        raise HTTPException(status_code=400, detail="Gmail not configured")
    return {"sent": True, "recipient": digest.email_sent}


# ---- Agent 7: Shorts Agent --------------------------------------------------
@router.post("/shorts", response_model=List[ShortsClip], tags=["shorts-agent"])
def generate_shorts(req: ShortsClipRequest) -> List[ShortsClip]:
    return shorts_agent.suggest_clips(req)


# ---- Competitors ------------------------------------------------------------
@router.get("/competitors", response_model=List[Competitor], tags=["competitors"])
def list_competitors() -> List[Competitor]:
    return MOCK_COMPETITORS
