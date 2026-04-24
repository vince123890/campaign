from datetime import datetime
from typing import List, Optional, Literal
from pydantic import BaseModel, Field


# ========== Channel Analyst ==========

class ChannelProfile(BaseModel):
    channel_name: str
    handle: str
    subscribers: int
    total_videos: int
    avg_views_per_video: int
    top_performing_topics: List[str]
    brand_voice_summary: str
    ideal_customer_avatar: str


# ========== Trend Scout ==========

class OutlierVideo(BaseModel):
    id: str
    platform: Literal["youtube", "x", "instagram"]
    title: str
    creator: str
    creator_subs: Optional[int] = None
    url: str
    thumbnail_url: Optional[str] = None
    views: int
    channel_avg_views: int
    outlier_score: float
    tier: Literal["normal", "strong", "viral"]
    published_at: datetime
    hook_transcript: Optional[str] = None
    topic: str


# ========== Script Writer ==========

class ScriptRequest(BaseModel):
    topic: str
    reference_outlier_id: Optional[str] = None
    target_length_minutes: int = 8
    tone: str = "conversational-authoritative"
    ideal_customer_avatar: Optional[str] = None


class Script(BaseModel):
    id: str
    topic: str
    title_options: List[str]
    hook: str = Field(..., description="First 30 seconds, fully scripted")
    intro_visual_notes: str
    bullet_points: List[str]
    cta: str
    created_at: datetime


# ========== Thumbnail Designer ==========

class ThumbnailRequest(BaseModel):
    topic: str
    reference_thumbnail_url: Optional[str] = None
    include_face: bool = True
    brand_style_notes: Optional[str] = None


class Thumbnail(BaseModel):
    id: str
    topic: str
    reference_url: Optional[str]
    generated_urls: List[str]
    title_overlay: str
    style_rationale: str


# ========== Video Editor ==========

class VideoEditRequest(BaseModel):
    source_video_path: str
    add_intro_layers: bool = True
    add_captions_for_intro_only: bool = True
    remove_filler_words: bool = True
    max_silence_gap_seconds: float = 0.5
    background_music: bool = True


class VideoEditJob(BaseModel):
    job_id: str
    status: Literal["queued", "processing", "ready_for_review", "published", "failed"]
    descript_project_url: Optional[str] = None
    preview_url: Optional[str] = None
    notes: str


# ========== Daily Reporter ==========

class DailyDigest(BaseModel):
    date: datetime
    outliers: List[OutlierVideo]
    recommended_scripts: List[Script]
    thumbnail_ideas: List[Thumbnail]
    competitor_activity: List[dict]
    sheet_url: Optional[str] = None
    email_sent: bool = False


# ========== Shorts Agent ==========

class ShortsClipRequest(BaseModel):
    long_form_video_id: str
    max_clips: int = 3
    clip_duration_seconds: int = 45


class ShortsClip(BaseModel):
    id: str
    parent_video_id: str
    start_seconds: float
    end_seconds: float
    caption: str
    hook: str


# ========== Competitor tracker ==========

class Competitor(BaseModel):
    channel_id: str
    name: str
    handle: str
    subscribers: int
    avg_views: int
    recent_outlier_count: int
    url: str
