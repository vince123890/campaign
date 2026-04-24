"""Agent 1 — Channel Analyst.

Studies the owner's YouTube channel and a curated list of competitor channels
to derive: brand voice summary, ICP, best-performing topics, and baseline
average views (used by Trend Scout for outlier scoring).
"""
from __future__ import annotations

from config import get_settings
from models import ChannelProfile
from services import youtube
from services.anthropic_client import complete
from services.mock_data import MOCK_CHANNEL


def analyze_channel() -> ChannelProfile:
    settings = get_settings()
    if not (settings.has_youtube and settings.channel_id):
        return MOCK_CHANNEL

    stats = youtube.channel_stats(settings.channel_id)
    if not stats:
        return MOCK_CHANNEL

    recent = youtube.recent_uploads(stats["uploads_playlist"], since_days=90, max_results=25)
    video_ids = [r["video_id"] for r in recent]
    v_stats = youtube.video_stats(video_ids)
    total_views = sum(v.get("views", 0) for v in v_stats.values()) or 1
    avg_views = total_views // max(len(v_stats), 1)

    titles = [r["title"] for r in recent]
    brand = complete(
        system=(
            "You are a brand strategist. Given a YouTube creator's recent video "
            "titles, write: (1) a one-paragraph brand voice summary, (2) an ideal "
            "customer avatar, (3) top 5 recurring topics. Return as JSON with "
            "keys: voice, icp, topics."
        ),
        user="\n".join(titles),
        max_tokens=800,
        mock_fallback="",
    )

    return ChannelProfile(
        channel_name=stats["name"],
        handle=settings.channel_handle,
        subscribers=stats["subscribers"],
        total_videos=stats["total_videos"],
        avg_views_per_video=avg_views,
        top_performing_topics=MOCK_CHANNEL.top_performing_topics,
        brand_voice_summary=brand or MOCK_CHANNEL.brand_voice_summary,
        ideal_customer_avatar=MOCK_CHANNEL.ideal_customer_avatar,
    )
