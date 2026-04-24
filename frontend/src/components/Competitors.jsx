export default function Competitors({ competitors }) {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl">Competitors</h1>
        <p className="text-brand-dark/70 mt-1">
          Channels the Trend Scout sweeps every night. Smaller creators get
          prioritised because they surface new formats first.
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-4">
        {competitors.map((c) => (
          <a
            key={c.channel_id}
            href={c.url}
            target="_blank"
            rel="noreferrer"
            className="card hover:border-brand-green transition-colors block"
          >
            <div className="flex items-start justify-between">
              <div>
                <div className="font-display text-xl text-brand-green">{c.name}</div>
                <div className="text-sm text-brand-dark/60">{c.handle}</div>
              </div>
              {c.recent_outlier_count > 0 && (
                <span className="pill bg-brand-brown text-white">
                  {c.recent_outlier_count} outliers
                </span>
              )}
            </div>
            <div className="mt-4 grid grid-cols-2 gap-4 text-sm">
              <div>
                <div className="text-xs uppercase tracking-wider text-brand-brown">
                  Subs
                </div>
                <div className="font-semibold">{c.subscribers.toLocaleString()}</div>
              </div>
              <div>
                <div className="text-xs uppercase tracking-wider text-brand-brown">
                  Avg views
                </div>
                <div className="font-semibold">{c.avg_views.toLocaleString()}</div>
              </div>
            </div>
          </a>
        ))}
      </div>
    </div>
  )
}
