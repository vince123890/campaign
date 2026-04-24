"""Agent 3 — Script Writer.

Given a topic (usually an outlier video the creator wants to riff on) produces:
 - 3 short title options (<= 10 words)
 - a fully scripted ~30s hook/intro
 - visual direction notes for the intro
 - body bullets (not full script, to keep delivery natural)
 - CTA
"""
from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone

from models import Script, ScriptRequest
from services.anthropic_client import complete
from services.mock_data import MOCK_SCRIPTS

SYSTEM = """You are a YouTube script writer for Sandy AI — warm, direct,
practical. Audience: solopreneurs / working parents building a personal brand
while holding a day job. Style: receipts not hype, live demos, honest cost
breakdowns, zero AI slop. Output STRICT JSON with keys:

  title_options: [3 strings, <= 10 words each]
  hook: one paragraph, ~30s when read aloud. Structure:
    (1) relatable pain, (2) the big miss if they ignore this,
    (3) concrete promise / value, (4) quick tease of the demo.
  intro_visual_notes: shot-by-shot for the first 30s
  bullet_points: 6-10 body beats (not full sentences)
  cta: 1 short sentence

Do not include code fences. Do not preface with text. JSON only.
"""


def write_script(req: ScriptRequest) -> Script:
    user = (
        f"Topic: {req.topic}\n"
        f"Target length: {req.target_length_minutes} min\n"
        f"Tone: {req.tone}\n"
        f"ICP: {req.ideal_customer_avatar or 'solopreneurs building personal brand'}\n"
    )
    if req.reference_outlier_id:
        user += f"Reference outlier id: {req.reference_outlier_id} (study the format, do not copy wording)\n"

    raw = complete(system=SYSTEM, user=user, max_tokens=1600, mock_fallback="")
    if not raw:
        base = MOCK_SCRIPTS[0].model_copy()
        base.id = f"script_{uuid.uuid4().hex[:8]}"
        base.topic = req.topic
        base.created_at = datetime.now(timezone.utc)
        return base

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        base = MOCK_SCRIPTS[0].model_copy()
        base.id = f"script_{uuid.uuid4().hex[:8]}"
        base.topic = req.topic
        base.created_at = datetime.now(timezone.utc)
        return base

    return Script(
        id=f"script_{uuid.uuid4().hex[:8]}",
        topic=req.topic,
        title_options=data.get("title_options", [])[:3],
        hook=data.get("hook", ""),
        intro_visual_notes=data.get("intro_visual_notes", ""),
        bullet_points=data.get("bullet_points", []),
        cta=data.get("cta", ""),
        created_at=datetime.now(timezone.utc),
    )
