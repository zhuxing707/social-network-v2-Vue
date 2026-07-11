import request from '../utils/request'

export default {
  namespaced: true,
  state: () => ({
    userProfile: null,
    loading: false
  }),
  mutations: {
    SET_USER_PROFILE(state, u) { state.userProfile = u },
    SET_LOADING(state, v) { state.loading = v }
  },
  actions: {
    async loadUserProfile({ commit }, userId) {
      commit('SET_LOADING', true)
      try {
        const u = await request.get(`/users/${userId}`)
        const { password: _pw, ...safe } = u
        commit('SET_USER_PROFILE', safe)
      } catch (e) {
        commit('SET_USER_PROFILE', null)
      } finally {
        commit('SET_LOADING', false)
      }
    },
    async searchUsers({ commit }, query) {
      if (!query.trim()) { commit('SET_USER_PROFILE', null); return }
      try {
        const allUsers = await request.get('/users')
        const q = query.toLowerCase()
        return allUsers
          .filter(u => u.username.toLowerCase().includes(q) || (u.nickname || '').toLowerCase().includes(q))
          .map(u => {
            const { password: _pw2, ...safe2 } = u
            return safe2
          })
      } catch (e) { return [] }
    }
  }
}
