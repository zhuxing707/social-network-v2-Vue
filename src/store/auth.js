import request from '../utils/request'

export default {
  namespaced: true,
  state: () => ({
    user: null,
    loginLoading: false,
    registerLoading: false,
    error: ''
  }),
  getters: {
    isLoggedIn: state => !!state.user,
    userId: state => state.user?.id ?? null,
    username: state => state.user?.username ?? '',
    displayName: state => state.user?.nickname || state.user?.username || ''
  },
  mutations: {
    SET_USER(state, user) { state.user = user },
    SET_LOGIN_LOADING(state, v) { state.loginLoading = v },
    SET_REGISTER_LOADING(state, v) { state.registerLoading = v },
    SET_ERROR(state, msg) { state.error = msg }
  },
  actions: {
    async login({ commit }, { credential, password }) {
      commit('SET_ERROR', '')
      commit('SET_LOGIN_LOADING', true)
      try {
        // Try username first, then email
        let users = await request.get('/users', { params: { username: credential } })
        
        if (users.length === 0) {
          users = await request.get('/users', { params: { email: credential } })
        }
        if (users.length === 0) {
          commit('SET_ERROR', '用户不存在')
          return false
        }
        const user = users[0]
        if (user.password !== password) {
          commit('SET_ERROR', '密码错误')
          return false
        }
        const safeUser = { ...user }
        delete safeUser.password
        safeUser.token = 'mock-token-' + Date.now()
        commit('SET_USER', safeUser)
        sessionStorage.setItem('sn_user', JSON.stringify(safeUser))
        return true
      } catch (e) {
        commit('SET_ERROR', '登录失败，请重试')
        return false
      } finally {
        commit('SET_LOGIN_LOADING', false)
      }
    },
    async register({ commit }, userData) {
      commit('SET_ERROR', '')
      commit('SET_REGISTER_LOADING', true)
      try {
        const exists = await request.get('/users', { params: { username: userData.username } })
        if (exists.length > 0) {
          commit('SET_ERROR', '用户名已被占用')
          return false
        }
        const emailExists = await request.get('/users', { params: { email: userData.email } })
        if (emailExists.length > 0) {
          commit('SET_ERROR', '邮箱已被注册')
          return false
        }
        const newUser = {
          username: userData.username,
          email: userData.email,
          password: userData.password,
          nickname: userData.nickname || userData.username,
          avatar: '',
          bio: '',
          gender: '',
          birthday: '',
          createdAt: Date.now()
        }
        const res = await request.post('/users', newUser)
        const safeUser = { ...res }
        delete safeUser.password
        safeUser.token = 'mock-token-' + Date.now()
        commit('SET_USER', safeUser)
        sessionStorage.setItem('sn_user', JSON.stringify(safeUser))
        return true
      } catch (e) {
        commit('SET_ERROR', '注册失败，请重试')
        return false
      } finally {
        commit('SET_REGISTER_LOADING', false)
      }
    },
    logout({ commit }) {
      commit('SET_USER', null)
      sessionStorage.removeItem('sn_user')
    },
    async updateProfile({ commit, state }, fields) {
      if (!state.user) return false
      try {
        const res = await request.patch(`/users/${state.user.id}`, fields)
        const updated = { ...state.user, ...res }
        commit('SET_USER', updated)
        sessionStorage.setItem('sn_user', JSON.stringify(updated))
        return true
      } catch (e) {
        return false
      }
    },
    initAuth({ commit }) {
      try {
        const raw = sessionStorage.getItem('sn_user')
        if (raw) {
          commit('SET_USER', JSON.parse(raw))
        }
      } catch (e) { /* ignore */ }
    }
  }
}
