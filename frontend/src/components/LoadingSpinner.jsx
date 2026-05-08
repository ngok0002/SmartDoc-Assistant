export default function LoadingSpinner({ text = 'Loading...' }) {
  return (
    <div className="flex items-center gap-2 text-gray-500 text-sm">
      <div className="w-4 h-4 border-2 border-indigo-500 border-t-transparent rounded-full animate-spin" />
      {text}
    </div>
  )
}
