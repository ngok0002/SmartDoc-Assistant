import { Link } from 'react-router-dom'

const features = [
  {
    icon: '📄',
    title: 'Upload PDFs',
    desc: 'Extract text from any technical PDF document instantly.',
  },
  {
    icon: '🔍',
    title: 'Smart Search',
    desc: 'TF-IDF + cosine similarity finds the most relevant passages.',
  },
  {
    icon: '💬',
    title: 'Ask Questions',
    desc: 'Get source-backed answers with similarity confidence scores.',
  },
]

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-white to-white">
      {/* Top nav */}
      <nav className="px-6 py-4 flex items-center justify-between border-b border-gray-100 bg-white/80 backdrop-blur">
        <span className="text-xl font-bold text-indigo-600 tracking-tight">SmartDoc AI</span>
        <div className="flex gap-3 items-center">
          <Link to="/login" className="text-sm text-gray-600 hover:text-indigo-600 transition-colors">
            Login
          </Link>
          <Link
            to="/register"
            className="text-sm bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 transition-colors font-medium"
          >
            Get started
          </Link>
        </div>
      </nav>

      {/* Hero */}
      <main className="max-w-4xl mx-auto px-6 py-28 text-center">
        <span className="inline-block bg-indigo-100 text-indigo-700 text-xs font-semibold px-3 py-1 rounded-full mb-6 uppercase tracking-wide">
          No external AI — fully self-contained
        </span>
        <h1 className="text-5xl font-extrabold text-gray-900 mb-6 leading-tight">
          AI-powered search for<br />
          <span className="text-indigo-600">technical documents</span>
        </h1>
        <p className="text-lg text-gray-500 mb-10 max-w-2xl mx-auto leading-relaxed">
          Upload PDFs, ask questions in plain English, and receive source-grounded answers
          powered by TF-IDF similarity search — no LLM, no cloud API, no data leaving your machine.
        </p>
        <div className="flex gap-4 justify-center flex-wrap">
          <Link
            to="/register"
            className="bg-indigo-600 text-white px-7 py-3 rounded-xl font-semibold hover:bg-indigo-700 transition-colors shadow-sm"
          >
            Start for free
          </Link>
          <Link
            to="/login"
            className="border border-gray-300 text-gray-700 px-7 py-3 rounded-xl font-semibold hover:bg-gray-50 transition-colors"
          >
            Sign in
          </Link>
        </div>

        {/* Feature cards */}
        <div className="mt-20 grid grid-cols-1 sm:grid-cols-3 gap-6 text-left">
          {features.map((f) => (
            <div key={f.title} className="bg-white rounded-xl p-6 border border-gray-200 shadow-sm">
              <div className="text-2xl mb-3">{f.icon}</div>
              <h3 className="font-semibold text-gray-900 mb-1">{f.title}</h3>
              <p className="text-sm text-gray-500 leading-relaxed">{f.desc}</p>
            </div>
          ))}
        </div>

        {/* How it works */}
        <div className="mt-20 bg-gray-900 rounded-2xl p-8 text-left">
          <p className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-4">
            How it works
          </p>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            {['PDF Upload', 'Text Extraction', 'TF-IDF Vectorisation', 'Cosine Similarity → Answer'].map(
              (step, i) => (
                <div key={step} className="flex items-start gap-2">
                  <span className="text-indigo-400 font-bold text-sm">{i + 1}.</span>
                  <span className="text-gray-300 text-sm">{step}</span>
                </div>
              ),
            )}
          </div>
        </div>
      </main>
    </div>
  )
}
