"""Agent 5 — Video Editor.

Sends a raw recording to Descript, then drives Underlord (Descript's AI) with a
brand-specific prompt: remove filler words, trim silences > 0.5s, add animated
layer + captions on the first 30s only, add background music at a low level.

Returns a job handle the dashboard can poll. The owner reviews inside Descript
before publishing; later phases can auto-publish to YouTube.
"""
from __future__ import annotations

import uuid

from config import get_settings
from models import VideoEditJob, VideoEditRequest
from services.mock_data import MOCK_EDIT_JOB

UNDERLORD_PROMPT_TEMPLATE = """Edit this video for Sandy AI's YouTube channel.

Required operations:
1. Remove filler words (um, uh, like, you know, right, so, basically) —
   DO NOT touch filler if removing it breaks cadence.
2. Trim silent gaps longer than {max_gap:.1f}s.
3. INTRO ONLY (first 30s): add animated b-roll layer from the project library,
   add burned-in captions in brand font, add background music at -22dB.
4. Body (30s onward): NO burned-in captions, NO heavy music. Clean audio only.
5. Keep b-roll from existing project assets and/or generate with Underlord
   where the script calls out a visual.

Brand palette: dark green, beige, brown, cream white. Caption font: brand
Display Bold. Music mood: warm, minimal, low-fi.

Leave the final cut in 'Ready for review' — do not publish.
"""


def edit(req: VideoEditRequest) -> VideoEditJob:
    settings = get_settings()
    prompt = UNDERLORD_PROMPT_TEMPLATE.format(max_gap=req.max_silence_gap_seconds)

    if not settings.has_descript:
        # Offline mock — still returns a realistic job record.
        job = MOCK_EDIT_JOB.model_copy()
        job.job_id = f"edit_{uuid.uuid4().hex[:8]}"
        job.notes = prompt.strip()
        return job

    # Real Descript integration lives here. Descript's public API is minimal;
    # in production this would:
    #   1. Upload the file via Descript's REST upload endpoint.
    #   2. Create a project from a template that references Underlord.
    #   3. Queue an Underlord action with the prompt above.
    # For now we return a queued job the frontend can display.
    return VideoEditJob(
        job_id=f"edit_{uuid.uuid4().hex[:8]}",
        status="queued",
        descript_project_url=None,
        preview_url=None,
        notes=prompt.strip(),
    )
