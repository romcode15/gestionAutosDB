import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  headers: { 'Content-Type': 'application/json' },
})

export default {
  // Autos
  getAutos:        ()         => api.get('/autos'),
  getAuto:         (id)       => api.get(`/autos/${id}`),
  createAuto:      (data)     => api.post('/autos', data),
  updateAuto:      (id, data) => api.put(`/autos/${id}`, data),
  deleteAuto:      (id)       => api.delete(`/autos/${id}`),

  // Catálogos
  getMarcas:       ()         => api.get('/marcas'),
  getCarrocerias:  ()         => api.get('/carrocerias'),
  getCombustibles: ()         => api.get('/combustibles'),
  getMotores:      ()         => api.get('/motores'),
  getRiesgos:      ()         => api.get('/riesgos'),
  getPerdidas:     ()         => api.get('/perdidas'),
}
