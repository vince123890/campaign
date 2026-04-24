"""Agent 4 — Thumbnail Designer.

Given a topic (and optionally a reference outlier thumbnail), produces:
 - a short title overlay (<= 5 words, readable on mobile)
 - 3 generated thumbnail variants in the creator's brand palette
 - a style rationale explaining what was borrowed vs swapped

Generation is done through Nano Banana Pro (or any image API behind an
OpenRouter-style gateway). Falls back to placeholder URLs offline.
"""
from __future__ import annotations

import uuid
from typing import List

import httpx

from config import get_settings
from models import Thumbnail, ThumbnailRequest
from services.anthropic_client import complete
from services.mock_data import MOCK_THUMBNAILS

BRAND_PROMPT = (
    "Color palette: dark forest green (#2d4a3e), warm beige (#f5ede0), "
    "brown (#8b6f47), cream white (#ffffff). Mood: grounded, warm, clean — "
    "not aggressive or neon. Include creator face on the right third, big "
    "left-side text, 1-2 supporting icons."
)


def _nano_banana_generate(prompt: str) -> str | None:
    settings = get_settings()
    if not settings.has_nano_banana:
        return None
    # Real Nano Banana Pro call would go here. Kept non-blocking & best-effort.
    try:
        resp = httpx.post(
            "https://api.nanobanana.ai/v1/generate",
            headers={"Authorization": f"Bearer {settings.nano_banana_api_key}"},
            json={"prompt": prompt, "aspect_ratio": "16:9"},
            timeout=30.0,
        )
        resp.raise_for_status()
        return resp.json().get("url")
    except Exception:
        return None


def design(req: ThumbnailRequest) -> Thumbnail:
    overlay = complete(
        system=(
            "You write YouTube thumbnail text overlays. Output ONLY the overlay, "
            "<= 5 words, high-contrast phrasing, no emoji."
        ),
        user=f"Topic: {req.topic}",
        max_tokens=60,
        mock_fallback="7 AI Agents Run My Channel",
    ).strip()

    rationale = complete(
        system=(
            "You explain thumbnail design choices in 2 sentences. Call out what "
            "was kept from the reference (framing, composition) and what was "
            "swapped to match the creator's brand."
        ),
        user=f"Topic: {req.topic}\nReference: {req.reference_thumbnail_url}\nBrand: {BRAND_PROMPT}",
        max_tokens=200,
        mock_fallback=MOCK_THUMBNAILS[0].style_rationale,
    )

    variants: List[str] = []
    for angle in ("bold text left, face right", "numeric focal point, minimal icons", "high-contrast cinematic"):
        prompt = f"{req.topic}. Title overlay: '{overlay}'. Style: {angle}. {BRAND_PROMPT}"
        url = _nano_banana_generate(prompt)
        if url:
            variants.append(url)

    if not variants:
        variants = list(MOCK_THUMBNAILS[0].generated_urls)

    return Thumbnail(
        id=f"thumb_{uuid.uuid4().hex[:8]}",
        topic=req.topic,
        reference_url=req.reference_thumbnail_url,
        generated_urls=variants,
        title_overlay=overlay,
        style_rationale=rationale,
    )
