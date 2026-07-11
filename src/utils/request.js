import axios from 'axios'

const service = axios.create({
  baseURL: '/api',
  timeout: 10000
})

// Request interceptor — attach auth token
service.interceptors.request.use(
  config => {
    const userStr = sessionStorage.getItem('sn_user')
    if (userStr) {
      try {
        const user = JSON.parse(userStr)
        if (user && user.token) {
          config.headers['Authorization'] = `Bearer ${user.token}`
        }
      } catch (e) { /* ignore */ }
    }
    return config
  },
  error => Promise.reject(error)
)

// Response interceptor
service.interceptors.response.use(
  response => response.data,
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

export default service
