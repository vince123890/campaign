"""Agent 2 — Trend Scout.

Daily sweep across YouTube, X and (phase 2) Instagram for outlier videos. An
outlier is a video whose views in the scoring window meaningfully exceed that
creator's typical performance:

    outlier_score = (video_views / channel_avg_views) * 100
    >= 200  strong
    >= 500  viral

Prioritises smaller creators (under 50k subs) because they surface new formats
before the big channels.
"""
from __future__ import annotations

from typing import List

from config import get_settings
from models import OutlierVideo
from services import youtube
from services.mock_data import MOCK_OUTLIERS


def find_outliers(competitor_channel_ids: List[str] | None = None) -> List[OutlierVideo]:
    settings = get_settings()
    if not settings.has_youtube or not competitor_channel_ids:
        return MOCK_OUTLIERS[: settings.max_outliers_per_day]

    results: List[OutlierVideo] = []
    for ch_id in competitor_channel_ids:
        stats = youtube.channel_stats(ch_id)
        if not stats:
            continue
        uploads = youtube.recent_uploads(
            stats["uploads_playlist"],
            since_days=settings.outlier_window_days,
        )
        if not uploads:
            continue
        v_stats = youtube.video_stats([u["video_id"] for u in uploads])

        # channel average from last 10 uploads
        hist_uploads = youtube.recent_uploads(stats["uploads_playlist"], since_days=180, max_results=10)
        hist_stats = youtube.video_stats([u["video_id"] for u in hist_uploads])
        hist_views = [s["views"] for s in hist_stats.values() if s.get("views", 0) > 0]
        channel_avg = sum(hist_views) // max(len(hist_views), 1) if hist_views else 1

        for up in uploads:
            vs = v_stats.get(up["video_id"])
            if not vs:
                continue
            score = youtube.calc_outlier_score(vs["views"], channel_avg)
            tier = youtube.tier_for(score, settings.outlier_strong_threshold, settings.outlier_viral_threshold)
            if tier == "normal":
                continue
            results.append(
                OutlierVideo(
                    id=f"yt_{up['video_id']}",
                    platform="youtube",
                    title=up["title"],
                    creator=vs["channel_title"],
                    creator_subs=stats["subscribers"],
                    url=f"https://youtube.com/watch?v={up['video_id']}",
                    thumbnail_url=up["thumbnail"],
                    views=vs["views"],
                    channel_avg_views=channel_avg,
                    outlier_score=score,
                    tier=tier,  # type: ignore[arg-type]
                    published_at=up["published_at"],
                    hook_transcript=None,
                    topic=up["title"],
                )
            )

    # prioritise small creators, then by score
    results.sort(
        key=lambda o: (0 if (o.creator_subs or 0) < 50_000 else 1, -o.outlier_score)
    )
    return results[: settings.max_outliers_per_day]


def find_x_outliers() -> List[OutlierVideo]:
    """Placeholder — requires X API v2 or RapidAPI scraper.

    Return empty when not configured so the UI falls back to mock outliers
    supplied through `find_outliers`.
    """
    settings = get_settings()
    if not settings.has_x:
        return []
    # Intentionally unimplemented beyond mock; wire up when X bearer token is set.
    return []
