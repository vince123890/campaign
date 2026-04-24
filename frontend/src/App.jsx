import { useEffect, useState } from 'react'
import Sidebar from './components/Sidebar.jsx'
import Overview from './components/Overview.jsx'
import OutlierTable from './components/OutlierTable.jsx'
import ScriptView from './components/ScriptView.jsx'
import ThumbnailGrid from './components/ThumbnailGrid.jsx'
import VideoEditor from './components/VideoEditor.jsx'
import Competitors from './components/Competitors.jsx'
import ShortsPanel from './components/ShortsPanel.jsx'
import { api } from './api.js'

export default function App() {
  const [tab, setTab] = useState('overview')
  const [channel, setChannel] = useState(null)
  const [outliers, setOutliers] = useState([])
  const [competitors, setCompetitors] = useState([])
  const [picked, setPicked] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    Promise.all([api.channel(), api.outliers(), api.competitors()])
      .then(([c, o, cp]) => {
        setChannel(c)
        setOutliers(o)
        setCompetitors(cp)
      })
      .catch((e) => setError(e.message))
  }, [])

  function handlePick(o) {
    setPicked(o)
    setTab('script')
  }

  return (
    <div className="min-h-screen flex">
      <Sidebar active={tab} onChange={setTab} channel={channel} />
      <main className="flex-1 px-8 py-10 max-w-6xl">
        {error && (
          <div className="card border-red-300 text-red-700 text-sm mb-6">
            API error: {error}. Is the backend running on :8000?
          </div>
        )}

        {tab === 'overview' && <Overview channel={channel} outliers={outliers} />}
        {tab === 'outliers' && <OutlierTable outliers={outliers} onPick={handlePick} />}
        {tab === 'script' && (
          <ScriptView
            seedTopic={picked?.topic}
            seedOutlierId={picked?.id}
            channel={channel}
          />
        )}
        {tab === 'thumbnails' && (
          <ThumbnailGrid
            seedTopic={picked?.topic}
            seedReference={picked?.thumbnail_url}
          />
        )}
        {tab === 'editor' && <VideoEditor />}
        {tab === 'competitors' && <Competitors competitors={competitors} />}
        {tab === 'shorts' && <ShortsPanel />}
      </main>
    </div>
  )
}
