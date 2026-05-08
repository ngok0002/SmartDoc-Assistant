import axios from 'axios'

// All requests go through the Vite dev-server proxy → FastAPI on port 8000
// No global Content-Type — axios sets application/json for objects and
// multipart/form-data (with boundary) for FormData automatically.
const api = axios.create({
  baseURL: '/',
})

// Attach JWT to every outgoing request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

// On 401 clear the stale token and send the user back to login
api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(err)
  },
)

export default api
