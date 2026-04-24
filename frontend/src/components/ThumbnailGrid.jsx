import { useEffect, useState } from 'react'
import { api } from '../api.js'

export default function ThumbnailGrid({ seedTopic, seedReference }) {
  const [topic, setTopic] = useState(seedTopic || 'Build a content creation team with 7 Claude agents')
  const [reference, setReference] = useState(seedReference || '')
  const [thumb, setThumb] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (seedTopic) setTopic(seedTopic)
    if (seedReference) setReference(seedReference)
  }, [seedTopic, seedReference])

  async function generate() {
    setLoading(true)
    try {
      const t = await api.createThumbnail({
        topic,
        reference_thumbnail_url: reference || null,
        include_face: true,
      })
      setThumb(t)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    generate()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl">Thumbnails</h1>
        <p className="text-brand-dark/70 mt-1">
          Reference the outlier's framing, swap in your palette. Generated with
          Nano Banana Pro.
        </p>
      </div>

      <div className="card flex flex-col md:flex-row gap-3">
        <input
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          className="flex-1 px-4 py-2 rounded-xl border border-brand-cream bg-brand-beige/60 focus:outline-none focus:ring-2 focus:ring-brand-green"
          placeholder="Topic"
        />
        <input
          value={reference}
          onChange={(e) => setReference(e.target.value)}
          className="md:w-72 px-4 py-2 rounded-xl border border-brand-cream bg-brand-beige/60 focus:outline-none focus:ring-2 focus:ring-brand-green"
          placeholder="Reference thumbnail URL (optional)"
        />
        <button onClick={generate} className="btn-primary">
          {loading ? 'Generating…' : 'Regenerate'}
        </button>
      </div>

      {thumb && (
        <>
          <div className="card">
            <div className="flex items-baseline gap-3 mb-3">
              <span className="pill bg-brand-green text-brand-beige">Overlay</span>
              <span className="font-display text-2xl text-brand-green">
                {thumb.title_overlay}
              </span>
            </div>
            <p className="text-brand-dark/80 leading-relaxed text-sm">
              {thumb.style_rationale}
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-4">
            {thumb.generated_urls.map((url, i) => (
              <div key={i} className="card p-3">
                <img
                  src={url}
                  alt={`variant ${i + 1}`}
                  className="w-full aspect-video object-cover rounded-xl"
                />
                <div className="mt-3 flex items-center justify-between text-xs text-brand-dark/60">
                  <span>Variant {i + 1}</span>
                  <a
                    href={url}
                    target="_blank"
                    rel="noreferrer"
                    className="font-semibold text-brand-green hover:underline"
                  >
                    Open
                  </a>
                </div>
              </div>
            ))}
          </div>

          {thumb.reference_url && (
            <div className="card">
              <div className="pill bg-brand-cream text-brand-brown mb-3">Reference</div>
              <img
                src={thumb.reference_url}
                alt="reference"
                className="max-w-md rounded-xl"
              />
            </div>
          )}
        </>
      )}
    </div>
  )
}
