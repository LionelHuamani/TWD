import axios from 'axios'

const api = axios.create({
  baseURL: 'https://automatic-space-orbit-4jgvvgjjq5qvh744w-5000.app.github.dev', // o tu dominio en producción
})

export default api
