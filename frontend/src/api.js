// Thin wrapper around the FastAPI service. Vite dev server proxies /api → :8000.

const BASE = import.meta.env.VITE_API_BASE || ''

async function request(path, options = {}) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
  })
  if (!res.ok) {
    const text = await res.text()
    throw new Error(`${res.status} ${res.statusText}: ${text}`)
  }
  return res.json()
}

export const api = {
  health: () => request('/api/health'),
  channel: () => request('/api/channel'),
  outliers: () => request('/api/trends/outliers'),
  competitors: () => request('/api/competitors'),
  digest: () => request('/api/digest'),
  sendDigestEmail: () => request('/api/digest/email', { method: 'POST' }),
  createScript: (body) =>
    request('/api/scripts', { method: 'POST', body: JSON.stringify(body) }),
  createThumbnail: (body) =>
    request('/api/thumbnails', { method: 'POST', body: JSON.stringify(body) }),
  editVideo: (body) =>
    request('/api/videos/edit', { method: 'POST', body: JSON.stringify(body) }),
  shorts: (body) =>
    request('/api/shorts', { method: 'POST', body: JSON.stringify(body) }),
}
