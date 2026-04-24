import { useState } from 'react'
import { api } from '../api.js'

export default function ShortsPanel() {
  const [videoId, setVideoId] = useState('long_form_001')
  const [clips, setClips] = useState([])
  const [loading, setLoading] = useState(false)

  async function generate() {
    setLoading(true)
    try {
      const c = await api.shorts({
        long_form_video_id: videoId,
        max_clips: 3,
        clip_duration_seconds: 45,
      })
      setClips(c)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl">Shorts — Phase 2</h1>
        <p className="text-brand-dark/70 mt-1">
          Repurpose long-form into vertical clips. Hooks rewritten by Claude.
        </p>
      </div>

      <div className="card flex gap-3">
        <input
          value={videoId}
          onChange={(e) => setVideoId(e.target.value)}
          className="flex-1 px-4 py-2 rounded-xl border border-brand-cream bg-brand-beige/60 focus:outline-none focus:ring-2 focus:ring-brand-green"
          placeholder="Long-form video id"
        />
        <button onClick={generate} className="btn-primary">
          {loading ? 'Clipping…' : 'Generate Clips'}
        </button>
      </div>

      <div className="grid md:grid-cols-3 gap-4">
        {clips.map((c) => (
          <div key={c.id} className="card">
            <div className="text-xs text-brand-brown uppercase tracking-wider">
              {c.start_seconds.toFixed(1)}s → {c.end_seconds.toFixed(1)}s
            </div>
            <p className="mt-2 font-display text-lg text-brand-green leading-snug">
              "{c.hook}"
            </p>
            <p className="mt-3 text-xs text-brand-dark/60">{c.caption}</p>
          </div>
        ))}
      </div>
    </div>
  )
}
