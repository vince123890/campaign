"""Deterministic sample data used when API keys are absent.

Lets the frontend render the full dashboard offline and also serves as reference
for the exact shape each agent returns.
"""
from datetime import datetime, timedelta, timezone

from models import (
    ChannelProfile,
    Competitor,
    OutlierVideo,
    Script,
    Thumbnail,
    VideoEditJob,
)

NOW = datetime.now(timezone.utc)


MOCK_CHANNEL = ChannelProfile(
    channel_name="Sandy AI",
    handle="@sandyaile",
    subscribers=550_000,
    total_videos=142,
    avg_views_per_video=18_500,
    top_performing_topics=[
        "AI agents for solopreneurs",
        "Claude Code workflows",
        "AI content creation systems",
        "Nano Banana Pro thumbnails",
        "Descript + Underlord editing",
    ],
    brand_voice_summary=(
        "Warm, direct, practical. Speaks to working parents and solopreneurs "
        "juggling a day job and a side channel. Leans on real receipts — live "
        "demos, dashboards, and honest cost breakdowns — not hype."
    ),
    ideal_customer_avatar=(
        "Solopreneur or side-hustler (25-45) building a personal brand while "
        "holding a full-time job. Wants AI leverage without babysitting "
        "prompts. Values systems > one-off tips."
    ),
)


MOCK_OUTLIERS = [
    OutlierVideo(
        id="yt_abc123",
        platform="youtube",
        title="I replaced my social media manager with 7 Claude agents",
        creator="Dan Martell",
        creator_subs=420_000,
        url="https://youtube.com/watch?v=abc123",
        thumbnail_url="https://i.ytimg.com/vi/abc123/hqdefault.jpg",
        views=184_000,
        channel_avg_views=42_000,
        outlier_score=438.1,
        tier="strong",
        published_at=NOW - timedelta(days=1, hours=4),
        hook_transcript=(
            "If you're trying to build a personal brand while working full time, "
            "you're missing one thing — a system. Here's the exact 7-agent stack "
            "I built in an afternoon."
        ),
        topic="AI content team for personal brand",
    ),
    OutlierVideo(
        id="yt_def456",
        platform="youtube",
        title="Claude Code built my YouTube thumbnail factory",
        creator="Riley Brown",
        creator_subs=48_000,
        url="https://youtube.com/watch?v=def456",
        thumbnail_url="https://i.ytimg.com/vi/def456/hqdefault.jpg",
        views=92_400,
        channel_avg_views=11_500,
        outlier_score=803.5,
        tier="viral",
        published_at=NOW - timedelta(days=2, hours=9),
        hook_transcript=(
            "My thumbnails used to take 45 minutes each. Now Claude Code "
            "generates 3 options in under 90 seconds and one of them always wins."
        ),
        topic="Nano Banana Pro thumbnail automation",
    ),
    OutlierVideo(
        id="x_ghi789",
        platform="x",
        title="Thread: Outlier score > vanity metrics. Here's the formula I use daily.",
        creator="@aiindie",
        creator_subs=27_500,
        url="https://x.com/aiindie/status/ghi789",
        thumbnail_url=None,
        views=310_000,
        channel_avg_views=18_000,
        outlier_score=1722.2,
        tier="viral",
        published_at=NOW - timedelta(hours=16),
        hook_transcript="Outlier = views / channel_avg * 100. Only watch what breaks 200.",
        topic="outlier score framework",
    ),
    OutlierVideo(
        id="yt_jkl012",
        platform="youtube",
        title="Descript + Underlord: the 0-to-published edit workflow",
        creator="Ali Abdaal",
        creator_subs=5_400_000,
        url="https://youtube.com/watch?v=jkl012",
        thumbnail_url="https://i.ytimg.com/vi/jkl012/hqdefault.jpg",
        views=71_200,
        channel_avg_views=380_000,
        outlier_score=18.7,
        tier="normal",
        published_at=NOW - timedelta(days=3, hours=1),
        hook_transcript="Underlord removes filler words, but that's barely 10% of what it does.",
        topic="Descript Underlord workflow",
    ),
    OutlierVideo(
        id="yt_mno345",
        platform="youtube",
        title="Why I cancelled ChatGPT and moved everything to Claude",
        creator="Indie Sandy",
        creator_subs=9_200,
        url="https://youtube.com/watch?v=mno345",
        thumbnail_url="https://i.ytimg.com/vi/mno345/hqdefault.jpg",
        views=41_800,
        channel_avg_views=3_100,
        outlier_score=1348.4,
        tier="viral",
        published_at=NOW - timedelta(days=1, hours=20),
        hook_transcript=(
            "I cancelled my ChatGPT subscription last week and I'm not going back. "
            "Here's what pushed me over, and the Claude stack I replaced it with."
        ),
        topic="moving from ChatGPT to Claude",
    ),
]


MOCK_SCRIPTS = [
    Script(
        id="script_001",
        topic="Build a content creation team with 7 Claude agents",
        title_options=[
            "I Built a 7-Agent Content Team With Claude Code",
            "Claude Code Runs My Entire YouTube Channel Now",
            "The 7-Agent System That Replaced My $8k Content Team",
        ],
        hook=(
            "Are you trying to build your personal brand while holding a full-time "
            "job? Here's the exact 7-agent system I built this week with Claude "
            "Code — scout, scripts, thumbnails, edits, digest — for under $80 a "
            "month. Live demo, no slop, honest cost breakdown at the end."
        ),
        intro_visual_notes=(
            "0-3s: cold open on dashboard. 3-8s: b-roll of me in PJs at laptop. "
            "8-20s: 3 quick UI snippets — outlier table, script view, thumbnail "
            "grid. 20-30s: cost breakdown card zoom-in."
        ),
        bullet_points=[
            "Why manual content creation burns out working parents",
            "The 7 agents and what each one owns",
            "Outlier score formula (views / avg * 100) + why 200 is the floor",
            "Live walkthrough: daily digest email → Google Sheet → dashboard",
            "Nano Banana Pro thumbnails that match your brand",
            "Descript + Underlord edit pipeline",
            "Cost breakdown: $74-$84/mo vs $4-8k/mo team",
            "Where human judgement still has to stay in the loop",
        ],
        cta="Grab the Notion template in the description and swap the niche for yours.",
        created_at=NOW,
    )
]


MOCK_THUMBNAILS = [
    Thumbnail(
        id="thumb_001",
        topic="Build a content creation team with 7 Claude agents",
        reference_url="https://i.ytimg.com/vi/abc123/hqdefault.jpg",
        generated_urls=[
            "https://placehold.co/1280x720/2d4a3e/f5ede0?text=7+AI+Agents+%7C+Sandy+AI",
            "https://placehold.co/1280x720/8b6f47/ffffff?text=Replaced+My+%248k+Team",
            "https://placehold.co/1280x720/2a2520/ede4d3?text=Claude+Code+%E2%86%92+YouTube",
        ],
        title_overlay="7 AI Agents Run My Channel",
        style_rationale=(
            "Kept Dan Martell's big-face + bold left-side text framing because it "
            "converts, but swapped to Sandy's beige/dark-green palette and added "
            "a subtle Claude orange accent on the number."
        ),
    )
]


MOCK_COMPETITORS = [
    Competitor(
        channel_id="UCxxx1",
        name="Dan Martell",
        handle="@danmartell",
        subscribers=420_000,
        avg_views=42_000,
        recent_outlier_count=3,
        url="https://youtube.com/@danmartell",
    ),
    Competitor(
        channel_id="UCxxx2",
        name="Riley Brown",
        handle="@rileybrown",
        subscribers=48_000,
        avg_views=11_500,
        recent_outlier_count=5,
        url="https://youtube.com/@rileybrown",
    ),
    Competitor(
        channel_id="UCxxx3",
        name="Ali Abdaal",
        handle="@aliabdaal",
        subscribers=5_400_000,
        avg_views=380_000,
        recent_outlier_count=1,
        url="https://youtube.com/@aliabdaal",
    ),
    Competitor(
        channel_id="UCxxx4",
        name="Indie Sandy",
        handle="@indiesandy",
        subscribers=9_200,
        avg_views=3_100,
        recent_outlier_count=4,
        url="https://youtube.com/@indiesandy",
    ),
]


MOCK_EDIT_JOB = VideoEditJob(
    job_id="edit_001",
    status="ready_for_review",
    descript_project_url="https://web.descript.com/project/mock",
    preview_url="https://placehold.co/1280x720/2d4a3e/f5ede0?text=Edit+Preview",
    notes=(
        "Removed 47 filler words, trimmed 38 gaps over 0.5s, added animated intro "
        "layer + captions on first 30s, background music at -22dB."
    ),
)
