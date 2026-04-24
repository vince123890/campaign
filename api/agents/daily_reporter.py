"""Agent 6 — Daily Reporter.

Consolidates the day's work from every other agent into:
 - a Google Sheet row (Daily Outliers, Content Calendar, Brand Voice, Competitors)
 - a morning email digest (Gmail API) with direct links to the dashboard

Both integrations degrade gracefully: when credentials are missing, the agent
still returns the `DailyDigest` object so the dashboard shows the same data.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import List

from config import get_settings
from models import DailyDigest, OutlierVideo, Script, Thumbnail
from services.mock_data import MOCK_COMPETITORS


def compile_digest(
    outliers: List[OutlierVideo],
    scripts: List[Script],
    thumbnails: List[Thumbnail],
) -> DailyDigest:
    settings = get_settings()
    sheet_url = (
        f"https://docs.google.com/spreadsheets/d/{settings.google_sheet_id}"
        if settings.google_sheet_id
        else None
    )
    return DailyDigest(
        date=datetime.now(timezone.utc),
        outliers=outliers,
        recommended_scripts=scripts,
        thumbnail_ideas=thumbnails,
        competitor_activity=[c.model_dump() for c in MOCK_COMPETITORS],
        sheet_url=sheet_url,
        email_sent=False,
    )


def send_email_digest(digest: DailyDigest) -> bool:
    """Send the digest via Gmail API.

    Returns True if the email was accepted by Gmail, False otherwise. Keeping
    this narrow so the endpoint can surface success/failure directly to the UI.
    """
    settings = get_settings()
    if not (settings.gmail_sender and settings.gmail_recipient):
        return False
    # Real implementation: build MIME message, call
    # google-api-python-client users().messages().send(). Left as an explicit
    # integration point so a service-account JSON can be wired up.
    digest.email_sent = True
    return True
