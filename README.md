# Sandy AI — Content Creation Team

Sistem otomatis **content creation team** yang terdiri dari 7 AI agent untuk membantu membangun personal brand / social media secara organik. Dibangun berdasarkan ide dari video "Building a Content Creation Team with Claude Code".

Terdiri dari dua bagian:

- **`api/`** — FastAPI service (Python) yang meng-host ke-7 AI agent dan mengintegrasikan Claude API, YouTube Data API, Nano Banana Pro, Descript, Gmail, dan Google Sheets.
- **`frontend/`** — Dashboard React + Vite + TailwindCSS (brand color dark green / beige / brown) untuk menampilkan outlier videos, content ideas, script hari ini, thumbnail, dan competitor tracker.

## 7 AI Agents

| # | Agent | Fungsi | Integrasi |
|---|-------|--------|-----------|
| 1 | Channel Analyst | Analisa channel & brand voice | YouTube Data API, Claude API |
| 2 | Trend Scout | Cari outlier videos (YouTube / X / IG) harian | YouTube Data API, X API |
| 3 | Script Writer | Tulis hook, intro, full script ala brand voice | Claude API |
| 4 | Thumbnail Designer | Generate thumbnail referensi + custom | Nano Banana Pro, Claude Vision |
| 5 | Video Editor | Auto-edit (remove filler, layer intro, captions) | Descript API (Underlord) |
| 6 | Daily Reporter | Compile ke Google Sheet + kirim email digest | Google Sheets, Gmail |
| 7 | Shorts Agent | Repurpose long-form jadi shorts (phase 2) | Descript API |

## Outlier Score

```
outlier_score = (video_views_in_window / channel_avg_views) * 100

>= 200  → strong outlier
>= 500  → viral outlier
```

Default window = 5 hari (bisa diubah jadi 48 jam untuk niche yang bergerak cepat).

## Quick Start

### 1. Backend API

```bash
cd api
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # isi API keys
uvicorn main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Dashboard: http://localhost:5173

## Environment Variables

Copy `api/.env.example` ke `api/.env`, lalu isi:

- `ANTHROPIC_API_KEY` — untuk semua agent (Claude)
- `YOUTUBE_API_KEY` — untuk Trend Scout & Channel Analyst
- `X_BEARER_TOKEN` — untuk trends X/Twitter
- `NANO_BANANA_API_KEY` — untuk thumbnail
- `DESCRIPT_API_KEY` — untuk video editing
- `GOOGLE_SHEETS_CREDENTIALS` — path ke service account JSON
- `GMAIL_SENDER` — email pengirim digest

Saat API keys belum diisi, service tetap jalan dengan **mock data** sehingga frontend bisa dikembangkan paralel.

## Biaya Estimasi

| Item | Biaya / bulan |
|------|---------------|
| Claude API | ~$40 |
| YouTube Data API | Gratis (quota) |
| Rapid API (X) | $10-$20 |
| Nano Banana Pro | $10-$20 |
| Descript | (existing subscription) |
| **Total** | **~$74 – $84** |

Bandingkan dengan hire manual: social media manager $2-4k + video editor $1-2k + researcher $1-2k = **$4-8k/bulan**.

## Arsitektur

```
┌─────────────────┐       ┌────────────────────────┐
│  React Dashboard│◄──────│   FastAPI Service      │
│  (Vite+Tailwind)│  REST │   /agents/*            │
└─────────────────┘       └────────────────────────┘
                                     │
            ┌────────────┬───────────┼───────────┬──────────────┐
            ▼            ▼           ▼           ▼              ▼
        Claude API   YouTube API  X API   Nano Banana     Descript API
```

## Lisensi

MIT — gunakan sebagai fondasi, sesuaikan dengan niche dan brand voice sendiri.
