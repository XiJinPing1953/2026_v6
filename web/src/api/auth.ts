import api from './index'

export interface LoginParams {
  username: string
  password: string
}

export function login(params: LoginParams) {
  return api.post('/auth/login', params)
}

export function getMe() {
  return api.get('/auth/me')
}
