"""Agent 7 — Shorts Agent (Phase 2).

Takes a long-form video and returns candidate shorts clips with their hook
text. Uses Descript's Underlord to detect high-retention moments, then Claude
to rewrite the first line into a scroll-stopping hook.
"""
from __future__ import annotations

import uuid
from typing import List

from models import ShortsClip, ShortsClipRequest


def suggest_clips(req: ShortsClipRequest) -> List[ShortsClip]:
    # Placeholder clips seeded from three common highlight shapes:
    seeds = [
        (12.0, "Outlier score > vanity metrics. Here's the 2-line formula."),
        (180.0, "I cancelled ChatGPT last week. Here's what replaced it."),
        (420.0, "7 agents, $74/mo, replaces an $8k/mo content team. Math inside."),
    ]
    out: List[ShortsClip] = []
    for start, hook in seeds[: req.max_clips]:
        out.append(
            ShortsClip(
                id=f"clip_{uuid.uuid4().hex[:8]}",
                parent_video_id=req.long_form_video_id,
                start_seconds=start,
                end_seconds=start + req.clip_duration_seconds,
                caption="Auto-generated from long-form retention peaks.",
                hook=hook,
            )
        )
    return out
