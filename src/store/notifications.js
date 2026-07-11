import request from '../utils/request'

export default {
  namespaced: true,
  state: () => ({
    items: [],
    loading: false
  }),
  getters: {
    unreadCount: state => state.items.filter(n => !n.read).length
  },
  mutations: {
    SET_ITEMS(state, items) { state.items = items },
    SET_LOADING(state, v) { state.loading = v },
    MARK_READ(state, id) { const n = state.items.find(x => x.id === id); if (n) n.read = true },
    MARK_ALL_READ(state) { state.items.forEach(n => { n.read = true }) }
  },
  actions: {
    async load({ commit, rootState }) {
      const user = rootState.auth.user
      if (!user) { commit('SET_ITEMS', []); return }
      commit('SET_LOADING', true)
      try {
        const allNotifs = await request.get('/notifications', { params: { userId: user.id } })
        commit('SET_ITEMS', allNotifs.sort((a, b) => b.createdAt - a.createdAt))
      } catch (e) {} finally {
        commit('SET_LOADING', false)
      }
    },
    async markRead({ commit }, notifId) {
      try {
        await request.patch(`/notifications/${notifId}`, { read: true })
        commit('MARK_READ', notifId)
      } catch (e) {}
    },
    async markAllRead({ commit, rootState }) {
      const user = rootState.auth.user
      if (!user) return
      try {
        const notifs = await request.get('/notifications', { params: { userId: user.id } })
        for (const n of notifs) {
          if (!n.read) {
            await request.patch(`/notifications/${n.id}`, { read: true })
          }
        }
        commit('MARK_ALL_READ')
      } catch (e) {}
    },
    async clearAll({ commit, rootState }) {
      const user = rootState.auth.user
      if (!user) return
      try {
        const notifs = await request.get('/notifications', { params: { userId: user.id } })
        for (const n of notifs) {
          await request.delete(`/notifications/${n.id}`)
        }
        commit('SET_ITEMS', [])
      } catch (e) {}
    }
  }
}
