"""YouTube Data API helpers for Channel Analyst & Trend Scout.

Implements only the narrow surface we need: list a channel's recent uploads, read
channel stats, and convert raw view numbers into an outlier score.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import List, Optional

from config import get_settings

try:
    from googleapiclient.discovery import build
except ImportError:  # pragma: no cover
    build = None  # type: ignore


def _yt():
    settings = get_settings()
    if not settings.has_youtube or build is None:
        return None
    return build("youtube", "v3", developerKey=settings.youtube_api_key, cache_discovery=False)


def channel_stats(channel_id: str) -> Optional[dict]:
    yt = _yt()
    if yt is None:
        return None
    resp = yt.channels().list(part="snippet,statistics,contentDetails", id=channel_id).execute()
    items = resp.get("items", [])
    if not items:
        return None
    item = items[0]
    stats = item["statistics"]
    return {
        "id": channel_id,
        "name": item["snippet"]["title"],
        "subscribers": int(stats.get("subscriberCount", 0)),
        "total_videos": int(stats.get("videoCount", 0)),
        "total_views": int(stats.get("viewCount", 0)),
        "uploads_playlist": item["contentDetails"]["relatedPlaylists"]["uploads"],
    }


def recent_uploads(uploads_playlist: str, since_days: int = 5, max_results: int = 25) -> List[dict]:
    yt = _yt()
    if yt is None:
        return []
    cutoff = datetime.now(timezone.utc) - timedelta(days=since_days)
    resp = yt.playlistItems().list(
        part="snippet,contentDetails",
        playlistId=uploads_playlist,
        maxResults=max_results,
    ).execute()
    out = []
    for item in resp.get("items", []):
        published = datetime.fromisoformat(item["contentDetails"]["videoPublishedAt"].replace("Z", "+00:00"))
        if published < cutoff:
            continue
        out.append(
            {
                "video_id": item["contentDetails"]["videoId"],
                "title": item["snippet"]["title"],
                "published_at": published,
                "thumbnail": item["snippet"]["thumbnails"].get("high", {}).get("url"),
            }
        )
    return out


def video_stats(video_ids: List[str]) -> dict:
    yt = _yt()
    if yt is None or not video_ids:
        return {}
    resp = yt.videos().list(part="statistics,snippet", id=",".join(video_ids)).execute()
    out = {}
    for item in resp.get("items", []):
        out[item["id"]] = {
            "views": int(item["statistics"].get("viewCount", 0)),
            "likes": int(item["statistics"].get("likeCount", 0)),
            "channel_title": item["snippet"]["channelTitle"],
        }
    return out


def calc_outlier_score(video_views: int, channel_avg_views: int) -> float:
    if channel_avg_views <= 0:
        return 0.0
    return round((video_views / channel_avg_views) * 100, 1)


def tier_for(score: float, strong: int, viral: int) -> str:
    if score >= viral:
        return "viral"
    if score >= strong:
        return "strong"
    return "normal"
