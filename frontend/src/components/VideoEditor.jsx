import { useState } from 'react'
import { api } from '../api.js'

export default function VideoEditor() {
  const [path, setPath] = useState('/uploads/raw_2026-04-24.mp4')
  const [maxGap, setMaxGap] = useState(0.5)
  const [job, setJob] = useState(null)
  const [loading, setLoading] = useState(false)

  async function submit() {
    setLoading(true)
    try {
      const j = await api.editVideo({
        source_video_path: path,
        add_intro_layers: true,
        add_captions_for_intro_only: true,
        remove_filler_words: true,
        max_silence_gap_seconds: Number(maxGap),
        background_music: true,
      })
      setJob(j)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl">Video Editor</h1>
        <p className="text-brand-dark/70 mt-1">
          Descript + Underlord. Intro gets layers, captions, and soft music.
          Body stays clean.
        </p>
      </div>

      <div className="card space-y-3">
        <label className="block">
          <span className="text-sm font-semibold text-brand-brown">Source video path</span>
          <input
            value={path}
            onChange={(e) => setPath(e.target.value)}
            className="mt-1 w-full px-4 py-2 rounded-xl border border-brand-cream bg-brand-beige/60 focus:outline-none focus:ring-2 focus:ring-brand-green"
          />
        </label>
        <label className="block">
          <span className="text-sm font-semibold text-brand-brown">
            Max silence gap (seconds)
          </span>
          <input
            type="number"
            step="0.1"
            value={maxGap}
            onChange={(e) => setMaxGap(e.target.value)}
            className="mt-1 w-40 px-4 py-2 rounded-xl border border-brand-cream bg-brand-beige/60 focus:outline-none focus:ring-2 focus:ring-brand-green"
          />
        </label>
        <button onClick={submit} className="btn-primary">
          {loading ? 'Queuing…' : 'Queue Edit Job'}
        </button>
      </div>

      {job && (
        <div className="card space-y-3">
          <div className="flex items-center gap-3">
            <span className="pill bg-brand-green text-brand-beige">
              {job.status.replace(/_/g, ' ')}
            </span>
            <span className="text-xs text-brand-dark/60">job id: {job.job_id}</span>
          </div>
          {job.preview_url && (
            <img
              src={job.preview_url}
              alt="preview"
              className="w-full max-w-xl aspect-video object-cover rounded-xl"
            />
          )}
          {job.descript_project_url && (
            <a
              href={job.descript_project_url}
              target="_blank"
              rel="noreferrer"
              className="btn-secondary w-fit"
            >
              Open in Descript
            </a>
          )}
          <pre className="text-xs whitespace-pre-wrap bg-brand-beige/60 p-4 rounded-xl text-brand-dark/80">
            {job.notes}
          </pre>
        </div>
      )}
    </div>
  )
}
