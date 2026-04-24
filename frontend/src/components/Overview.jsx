import { useEffect, useState } from 'react'
import { api } from '../api.js'

function Stat({ label, value, sublabel }) {
  return (
    <div className="card">
      <div className="text-xs uppercase tracking-wider text-brand-brown font-semibold">
        {label}
      </div>
      <div className="mt-2 text-3xl font-display text-brand-green">{value}</div>
      {sublabel && <div className="text-xs text-brand-dark/60 mt-1">{sublabel}</div>}
    </div>
  )
}

export default function Overview({ channel, outliers }) {
  const [sendState, setSendState] = useState('idle')

  const strong = outliers.filter((o) => o.tier !== 'normal').length
  const viral = outliers.filter((o) => o.tier === 'viral').length

  async function sendEmail() {
    setSendState('sending')
    try {
      await api.sendDigestEmail()
      setSendState('sent')
    } catch (e) {
      setSendState('error')
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex items-start justify-between gap-4">
        <div>
          <h1 className="text-3xl">Daily Digest</h1>
          <p className="text-brand-dark/70 mt-1 max-w-2xl">
            Everything the 7 agents found for you today. Review, tweak the
            script, then hit record.
          </p>
        </div>
        <button onClick={sendEmail} className="btn-primary whitespace-nowrap">
          {sendState === 'sending' ? 'Sending…' : sendState === 'sent' ? 'Sent ✓' : sendState === 'error' ? 'Email not configured' : 'Send Digest Email'}
        </button>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <Stat
          label="Subscribers"
          value={channel ? channel.subscribers.toLocaleString() : '—'}
          sublabel={channel?.handle}
        />
        <Stat
          label="Avg views / video"
          value={channel ? channel.avg_views_per_video.toLocaleString() : '—'}
        />
        <Stat label="Outliers today" value={strong} sublabel="score ≥ 200" />
        <Stat label="Viral hits" value={viral} sublabel="score ≥ 500" />
      </div>

      {channel && (
        <div className="card">
          <div className="flex items-center gap-2 mb-3">
            <span className="pill bg-brand-cream text-brand-brown">Brand voice</span>
          </div>
          <p className="text-brand-dark/80 leading-relaxed">
            {channel.brand_voice_summary}
          </p>
          <div className="mt-4 text-sm">
            <span className="font-semibold text-brand-brown">ICP: </span>
            <span className="text-brand-dark/80">{channel.ideal_customer_avatar}</span>
          </div>
          <div className="mt-4 flex flex-wrap gap-2">
            {channel.top_performing_topics.map((t) => (
              <span key={t} className="pill bg-brand-green/10 text-brand-green">
                {t}
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}
