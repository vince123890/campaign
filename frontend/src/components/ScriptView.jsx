import { useEffect, useState } from 'react'
import { api } from '../api.js'

export default function ScriptView({ seedTopic, seedOutlierId, channel }) {
  const [topic, setTopic] = useState(seedTopic || 'Build a content creation team with 7 Claude agents')
  const [outlierId, setOutlierId] = useState(seedOutlierId || '')
  const [script, setScript] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  useEffect(() => {
    if (seedTopic) setTopic(seedTopic)
    if (seedOutlierId) setOutlierId(seedOutlierId)
  }, [seedTopic, seedOutlierId])

  async function generate() {
    setLoading(true)
    setError(null)
    try {
      const s = await api.createScript({
        topic,
        reference_outlier_id: outlierId || null,
        target_length_minutes: 8,
        tone: 'conversational-authoritative',
        ideal_customer_avatar: channel?.ideal_customer_avatar,
      })
      setScript(s)
    } catch (e) {
      setError(e.message)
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
        <h1 className="text-3xl">Today's Script</h1>
        <p className="text-brand-dark/70 mt-1">
          Intro is fully scripted. Body stays as beats so your delivery feels
          natural on camera.
        </p>
      </div>

      <div className="card flex flex-col md:flex-row gap-3 items-stretch md:items-center">
        <input
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          className="flex-1 px-4 py-2 rounded-xl border border-brand-cream bg-brand-beige/60 focus:outline-none focus:ring-2 focus:ring-brand-green"
          placeholder="Topic"
        />
        <input
          value={outlierId}
          onChange={(e) => setOutlierId(e.target.value)}
          className="md:w-56 px-4 py-2 rounded-xl border border-brand-cream bg-brand-beige/60 focus:outline-none focus:ring-2 focus:ring-brand-green"
          placeholder="Reference outlier id (optional)"
        />
        <button onClick={generate} className="btn-primary">
          {loading ? 'Writing…' : 'Regenerate'}
        </button>
      </div>

      {error && (
        <div className="card border-red-300 text-red-700 text-sm">{error}</div>
      )}

      {script && (
        <div className="grid md:grid-cols-2 gap-6">
          <div className="card">
            <div className="pill bg-brand-cream text-brand-brown mb-3">Titles</div>
            <ul className="space-y-2">
              {script.title_options.map((t, i) => (
                <li key={i} className="text-brand-dark">
                  <span className="font-display text-lg">{t}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="card">
            <div className="pill bg-brand-green text-brand-beige mb-3">
              Hook · first 30s (fully scripted)
            </div>
            <p className="text-brand-dark leading-relaxed">{script.hook}</p>
          </div>

          <div className="card">
            <div className="pill bg-brand-cream text-brand-brown mb-3">Intro visual notes</div>
            <p className="text-brand-dark/80 whitespace-pre-line leading-relaxed">
              {script.intro_visual_notes}
            </p>
          </div>

          <div className="card">
            <div className="pill bg-brand-cream text-brand-brown mb-3">Body beats</div>
            <ul className="space-y-2 list-disc list-inside text-brand-dark/90">
              {script.bullet_points.map((b, i) => (
                <li key={i}>{b}</li>
              ))}
            </ul>
            <div className="mt-4 pt-4 border-t border-brand-cream text-sm">
              <span className="font-semibold text-brand-brown">CTA: </span>
              {script.cta}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
