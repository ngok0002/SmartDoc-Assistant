import { useState } from 'react'

export default function SourceCard({ source, index }) {
  const [expanded, setExpanded] = useState(false)

  const scoreColor =
    source.score >= 0.3
      ? 'bg-green-100 text-green-700'
      : source.score >= 0.1
      ? 'bg-yellow-100 text-yellow-700'
      : 'bg-gray-100 text-gray-500'

  return (
    <div className="border border-gray-200 rounded-lg p-4 bg-white">
      <div className="flex items-center justify-between mb-2">
        <span className="text-sm font-medium text-gray-700">Source {index + 1}</span>
        <span className={`text-xs font-semibold px-2 py-0.5 rounded-full ${scoreColor}`}>
          {(source.score * 100).toFixed(1)}% match
        </span>
      </div>
      <p className="text-sm text-gray-600 leading-relaxed">
        {expanded ? source.chunk : `${source.chunk.slice(0, 200)}...`}
      </p>
      <button
        onClick={() => setExpanded(!expanded)}
        className="mt-2 text-xs text-indigo-600 hover:underline"
      >
        {expanded ? 'Show less' : 'Show more'}
      </button>
    </div>
  )
}
