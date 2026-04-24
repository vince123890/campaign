"""Lightweight Anthropic client wrapper.

All agents call Claude via this module so swapping models (opus 4.7 / sonnet 4.6 /
haiku 4.5) stays in one place. Falls back to deterministic mock output when
`ANTHROPIC_API_KEY` is not set so the dashboard can be developed offline.
"""
from __future__ import annotations

from typing import Optional

from config import get_settings

try:
    from anthropic import Anthropic
except ImportError:  # pragma: no cover
    Anthropic = None  # type: ignore


DEFAULT_MODEL = "claude-opus-4-7"
FAST_MODEL = "claude-sonnet-4-6"


def _client() -> Optional["Anthropic"]:
    settings = get_settings()
    if not settings.has_anthropic or Anthropic is None:
        return None
    return Anthropic(api_key=settings.anthropic_api_key)


def complete(
    system: str,
    user: str,
    *,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 2048,
    mock_fallback: str = "",
) -> str:
    """Send a single-turn prompt to Claude and return the text response.

    If credentials are missing, returns `mock_fallback` unchanged so the caller
    can ship a realistic demo payload.
    """
    client = _client()
    if client is None:
        return mock_fallback

    resp = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    parts = []
    for block in resp.content:
        if getattr(block, "type", None) == "text":
            parts.append(block.text)
    return "".join(parts).strip()
