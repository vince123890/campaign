const TABS = [
  { id: 'overview', label: 'Overview', icon: '◐' },
  { id: 'outliers', label: 'Outlier Videos', icon: '↗' },
  { id: 'script', label: "Today's Script", icon: '✎' },
  { id: 'thumbnails', label: 'Thumbnails', icon: '▢' },
  { id: 'editor', label: 'Video Editor', icon: '▶' },
  { id: 'competitors', label: 'Competitors', icon: '◇' },
  { id: 'shorts', label: 'Shorts (Phase 2)', icon: '▼' },
]

export default function Sidebar({ active, onChange, channel }) {
  return (
    <aside className="w-64 shrink-0 bg-brand-green text-brand-beige min-h-screen px-5 py-8 flex flex-col">
      <div className="mb-10">
        <div className="font-display text-2xl leading-tight">Sandy AI</div>
        <div className="text-xs uppercase tracking-widest text-brand-cream/70 mt-1">
          Content Team
        </div>
      </div>

      <nav className="flex-1 space-y-1">
        {TABS.map((t) => (
          <button
            key={t.id}
            onClick={() => onChange(t.id)}
            className={`w-full text-left px-3 py-2 rounded-lg flex items-center gap-3 text-sm transition-colors ${
              active === t.id
                ? 'bg-brand-beige text-brand-dark font-semibold'
                : 'hover:bg-brand-green-light text-brand-cream'
            }`}
          >
            <span className="w-5 text-center opacity-80">{t.icon}</span>
            <span>{t.label}</span>
          </button>
        ))}
      </nav>

      {channel && (
        <div className="mt-6 pt-6 border-t border-brand-green-light/60 text-xs text-brand-cream/80">
          <div className="font-semibold text-brand-beige">{channel.channel_name}</div>
          <div>{channel.handle}</div>
          <div className="mt-2">
            {channel.subscribers.toLocaleString()} subs · {channel.total_videos} videos
          </div>
        </div>
      )}
    </aside>
  )
}
