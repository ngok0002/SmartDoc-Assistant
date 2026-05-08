import { useState, useEffect, useRef } from 'react'
import { useParams, Link } from 'react-router-dom'
import api from '../api/client'
import Navbar from '../components/Navbar'
import LoadingSpinner from '../components/LoadingSpinner'
import SourceCard from '../components/SourceCard'

const AI_ACTIONS = [
  { label: 'Summarise', endpoint: 'summarise', icon: '📋' },
  { label: 'Generate FAQ', endpoint: 'faq', icon: '❓' },
  { label: 'Key Points', endpoint: 'key-points', icon: '📌' },
  { label: 'Explain Simply', endpoint: 'explain-simple', icon: '💡' },
]

export default function DocumentChat() {
  const { id } = useParams()
  const [doc, setDoc] = useState(null)
  const [history, setHistory] = useState([])
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState(null)
  const [sources, setSources] = useState([])
  const [pageLoading, setPageLoading] = useState(true)
  const [asking, setAsking] = useState(false)
  const [actionLoading, setActionLoading] = useState('')
  const [actionResult, setActionResult] = useState(null)
  const [error, setError] = useState('')
  const historyEndRef = useRef(null)

  useEffect(() => {
    Promise.all([api.get(`/documents/${id}`), api.get(`/documents/${id}/history`)])
      .then(([docRes, histRes]) => {
        setDoc(docRes.data)
        setHistory(histRes.data)
      })
      .catch(() => setError('Failed to load document.'))
      .finally(() => setPageLoading(false))
  }, [id])

  // Scroll the history panel to the bottom whenever a new entry is added
  useEffect(() => {
    historyEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [history])

  async function handleAsk(e) {
    e.preventDefault()
    if (!question.trim()) return
    setAsking(true)
    setError('')
    setAnswer(null)
    setSources([])
    setActionResult(null)

    try {
      const res = await api.post(`/documents/${id}/ask`, { question })
      setAnswer(res.data.answer)
      setSources(res.data.sources)
      // Optimistically add to local history so the user sees it immediately
      setHistory((prev) => [
        ...prev,
        {
          id: Date.now(),
          question,
          answer: res.data.answer,
          created_at: new Date().toISOString(),
        },
      ])
      setQuestion('')
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to get an answer.')
    } finally {
      setAsking(false)
    }
  }

  async function handleAction(action) {
    setActionLoading(action.endpoint)
    setError('')
    setAnswer(null)
    setSources([])
    setActionResult(null)
    try {
      const res = await api.post(`/documents/${id}/${action.endpoint}`)
      setActionResult({ label: action.label, result: res.data.result })
    } catch (err) {
      setError(err.response?.data?.detail || 'Action failed.')
    } finally {
      setActionLoading('')
    }
  }

  if (pageLoading) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="flex justify-center py-24">
          <LoadingSpinner text="Loading document..." />
        </div>
      </div>
    )
  }

  if (error && !doc) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="max-w-xl mx-auto px-6 py-20 text-center">
          <p className="text-red-500 mb-4">{error}</p>
          <Link to="/dashboard" className="text-indigo-600 hover:underline text-sm">
            ← Back to dashboard
          </Link>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      <Navbar />

      <div className="flex-1 max-w-6xl mx-auto w-full px-4 py-6 grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* ── Left column: chat ── */}
        <div className="lg:col-span-2 flex flex-col gap-4">
          {/* Document header */}
          <div className="bg-white rounded-xl border border-gray-200 p-4 flex items-center gap-3">
            <span className="text-2xl">📄</span>
            <div className="flex-1 min-w-0">
              <h1 className="font-semibold text-gray-900 truncate">{doc?.filename}</h1>
              <Link to="/dashboard" className="text-xs text-indigo-600 hover:underline">
                ← Back to dashboard
              </Link>
            </div>
          </div>

          {/* AI action buttons */}
          <div className="flex flex-wrap gap-2">
            {AI_ACTIONS.map((action) => (
              <button
                key={action.endpoint}
                onClick={() => handleAction(action)}
                disabled={!!actionLoading || asking}
                className="flex items-center gap-1.5 text-sm border border-gray-200 bg-white px-4 py-2 rounded-lg hover:bg-indigo-50 hover:border-indigo-300 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {actionLoading === action.endpoint ? (
                  <div className="w-3.5 h-3.5 border-2 border-indigo-500 border-t-transparent rounded-full animate-spin" />
                ) : (
                  <span>{action.icon}</span>
                )}
                {action.label}
              </button>
            ))}
          </div>

          {/* Action result panel */}
          {actionResult && (
            <div className="bg-indigo-50 border border-indigo-200 rounded-xl p-5">
              <p className="text-xs font-semibold text-indigo-500 uppercase tracking-wide mb-2">
                {actionResult.label}
              </p>
              <p className="text-sm text-gray-700 whitespace-pre-wrap leading-relaxed">
                {actionResult.result}
              </p>
            </div>
          )}

          {/* Chat history */}
          {history.length > 0 && (
            <div className="bg-white rounded-xl border border-gray-200 p-4 max-h-72 overflow-y-auto space-y-4">
              <p className="text-xs font-semibold text-gray-400 uppercase tracking-wide">
                Chat history
              </p>
              {history.map((entry) => (
                <div key={entry.id} className="space-y-1 border-b border-gray-100 pb-3 last:border-0">
                  <p className="text-sm font-semibold text-indigo-700">Q: {entry.question}</p>
                  <p className="text-sm text-gray-600 leading-relaxed">A: {entry.answer}</p>
                </div>
              ))}
              <div ref={historyEndRef} />
            </div>
          )}

          {/* Latest answer */}
          {answer && (
            <div className="bg-white rounded-xl border border-gray-200 p-5">
              <p className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-2">Answer</p>
              <p className="text-sm text-gray-700 whitespace-pre-wrap leading-relaxed">{answer}</p>
            </div>
          )}

          {error && (
            <div className="bg-red-50 border border-red-200 text-red-600 text-sm rounded-lg px-4 py-3">
              {error}
            </div>
          )}

          {/* Question input */}
          <form onSubmit={handleAsk} className="flex gap-2">
            <input
              type="text"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Ask a question about this document..."
              disabled={asking}
              className="flex-1 border border-gray-300 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 transition disabled:opacity-60"
            />
            <button
              type="submit"
              disabled={asking || !question.trim()}
              className="bg-indigo-600 text-white px-6 py-3 rounded-xl font-semibold hover:bg-indigo-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed min-w-[80px]"
            >
              {asking ? (
                <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin mx-auto" />
              ) : (
                'Ask'
              )}
            </button>
          </form>
        </div>

        {/* ── Right column: sources + how it works ── */}
        <div className="flex flex-col gap-4">
          <div className="bg-white rounded-xl border border-gray-200 p-4">
            <p className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-3">
              Source Evidence
            </p>
            {sources.length === 0 ? (
              <p className="text-sm text-gray-400 leading-relaxed">
                Ask a question to see the most relevant sections from the document here.
              </p>
            ) : (
              <div className="space-y-3">
                {sources.map((source, i) => (
                  <SourceCard key={i} source={source} index={i} />
                ))}
              </div>
            )}
          </div>

          {/* How it works mini-guide */}
          <div className="bg-gray-50 rounded-xl border border-gray-100 p-4">
            <p className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-2">
              How it works
            </p>
            <ol className="text-xs text-gray-500 space-y-1.5 list-decimal list-inside leading-relaxed">
              <li>Document is split into 120-word chunks</li>
              <li>TF-IDF vectorises chunks &amp; your question</li>
              <li>Cosine similarity ranks the best matches</li>
              <li>Top match becomes the answer; all matches shown as sources</li>
            </ol>
          </div>
        </div>
      </div>
    </div>
  )
}
