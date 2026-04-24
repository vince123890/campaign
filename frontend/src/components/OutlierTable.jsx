function tierBadge(tier) {
  if (tier === 'viral') return 'bg-brand-brown text-white'
  if (tier === 'strong') return 'bg-brand-green text-brand-beige'
  return 'bg-brand-cream text-brand-dark'
}

function platformBadge(p) {
  const map = { youtube: 'YT', x: 'X', instagram: 'IG' }
  return map[p] || p
}

function fmt(n) {
  return n.toLocaleString()
}

export default function OutlierTable({ outliers, onPick }) {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl">Outlier Videos</h1>
        <p className="text-brand-dark/70 mt-1">
          Score = (views in window / channel's avg views) × 100. Small creators
          surfaced first.
        </p>
      </div>

      <div className="card p-0 overflow-hidden">
        <table className="w-full text-sm">
          <thead className="bg-brand-cream text-brand-brown uppercase text-xs tracking-wider">
            <tr>
              <th className="text-left px-5 py-3">Video</th>
              <th className="text-left px-3 py-3">Creator</th>
              <th className="text-right px-3 py-3">Views</th>
              <th className="text-right px-3 py-3">Ch. Avg</th>
              <th className="text-right px-3 py-3">Score</th>
              <th className="text-left px-3 py-3">Tier</th>
              <th className="px-5 py-3"></th>
            </tr>
          </thead>
          <tbody>
            {outliers.map((o) => (
              <tr
                key={o.id}
                className="border-t border-brand-cream/70 hover:bg-brand-beige/60 transition-colors"
              >
                <td className="px-5 py-3 max-w-md">
                  <div className="flex items-center gap-3">
                    <span className="pill bg-brand-green/10 text-brand-green">
                      {platformBadge(o.platform)}
                    </span>
                    <a
                      href={o.url}
                      target="_blank"
                      rel="noreferrer"
                      className="font-medium text-brand-dark hover:text-brand-green line-clamp-2"
                    >
                      {o.title}
                    </a>
                  </div>
                </td>
                <td className="px-3 py-3">
                  <div className="text-brand-dark">{o.creator}</div>
                  {o.creator_subs != null && (
                    <div className="text-xs text-brand-dark/60">
                      {fmt(o.creator_subs)} subs
                    </div>
                  )}
                </td>
                <td className="px-3 py-3 text-right tabular-nums">{fmt(o.views)}</td>
                <td className="px-3 py-3 text-right tabular-nums text-brand-dark/60">
                  {fmt(o.channel_avg_views)}
                </td>
                <td className="px-3 py-3 text-right font-semibold tabular-nums">
                  {o.outlier_score}
                </td>
                <td className="px-3 py-3">
                  <span className={`pill ${tierBadge(o.tier)}`}>{o.tier}</span>
                </td>
                <td className="px-5 py-3 text-right">
                  <button
                    onClick={() => onPick?.(o)}
                    className="text-xs font-semibold text-brand-green hover:underline"
                  >
                    Write script →
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
