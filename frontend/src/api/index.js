import axios from 'axios'
import { ElMessage } from 'element-plus'

const api = axios.create({
  baseURL: '/api',
  timeout: 15000
})

api.interceptors.request.use((config) => {
  // 仅后台接口携带凭据，避免泄漏到公开接口
  const token = localStorage.getItem('finorbit_admin_token')
  if (token && config.url?.startsWith('/admin')) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    const status = error.response?.status
    const detail = error.response?.data?.detail || error.message || '请求失败'
    if (status === 401 && window.location.pathname.startsWith('/admin')) {
      localStorage.removeItem('finorbit_admin_token')
      window.location.href = '/admin/login'
    } else {
      ElMessage.error(typeof detail === 'string' ? detail : '请求失败')
    }
    return Promise.reject(error)
  }
)

export const publicApi = {
  events: (params) => api.get('/events', { params }),
  event: (id) => api.get(`/events/${id}`),
  news: (params) => api.get('/news', { params }),
  article: (id) => api.get(`/news/${id}`),
  exhibitors: (params) => api.get('/exhibitors', { params }),
  register: (data) => api.post('/registrations', data)
}

export const adminApi = {
  login: (data) => api.post('/admin/login', data),
  logout: () => api.post('/admin/logout'),
  me: () => api.get('/admin/me'),
  stats: () => api.get('/admin/stats'),
  list: (resource) => api.get(`/admin/${resource}`),
  create: (resource, data) => api.post(`/admin/${resource}`, data),
  update: (resource, id, data) => api.put(`/admin/${resource}/${id}`, data),
  remove: (resource, id) => api.delete(`/admin/${resource}/${id}`)
}

export default api
