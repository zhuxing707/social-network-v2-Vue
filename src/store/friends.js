import request from '../utils/request'

export default {
  namespaced: true,
  state: () => ({
    friendList: [],
    pendingRequests: [],
    sentRequests: [],
    searchResults: [],
    loading: false
  }),
  mutations: {
    SET_FRIEND_LIST(state, list) { state.friendList = list },
    SET_PENDING_REQUESTS(state, list) { state.pendingRequests = list },
    SET_SENT_REQUESTS(state, list) { state.sentRequests = list },
    SET_SEARCH_RESULTS(state, list) { state.searchResults = list },
    SET_LOADING(state, v) { state.loading = v }
  },
  actions: {
    async loadAll({ commit, rootState }) {
      const user = rootState.auth.user
      if (!user) return
      commit('SET_LOADING', true)
      try {
        const [friendships, allUsers] = await Promise.all([
          request.get('/friendships'),
          request.get('/users')
        ])
        const userMap = {}
        allUsers.forEach(u => { const { password: _pw, ...safe } = u; userMap[u.id] = safe })

        const friendIds = friendships
          .filter(f => f.status === 'confirmed' && (f.fromUserId === user.id || f.toUserId === user.id))
          .map(f => f.fromUserId === user.id ? f.toUserId : f.fromUserId)
        commit('SET_FRIEND_LIST', friendIds.map(id => userMap[id]).filter(Boolean))

        const pendings = friendships.filter(f => f.toUserId === user.id && f.status === 'pending')
        commit('SET_PENDING_REQUESTS', pendings.map(f => ({ friendshipId: f.id, ...userMap[f.fromUserId] })).filter(Boolean))

        const sents = friendships.filter(f => f.fromUserId === user.id && f.status === 'pending')
        commit('SET_SENT_REQUESTS', sents.map(f => ({ friendshipId: f.id, ...userMap[f.toUserId] })).filter(Boolean))
      } catch (e) { /* ignore */ } finally {
        commit('SET_LOADING', false)
      }
    },
    async search({ commit, rootState }, query) {
      if (!query.trim()) { commit('SET_SEARCH_RESULTS', []); return }
      try {
        const [allUsers, friendships] = await Promise.all([
          request.get('/users'),
          request.get('/friendships')
        ])
        const q = query.toLowerCase()
        const currentId = rootState.auth.user?.id
        const filtered = allUsers.filter(u =>
          u.id !== currentId &&
          (u.username.toLowerCase().includes(q) || (u.nickname || '').toLowerCase().includes(q))
        ).map(u => { const { password: _pw, ...safe } = u; return safe })

        commit('SET_SEARCH_RESULTS', filtered.map(u => ({
          ...u,
          friendshipStatus: getFriendshipStatus(friendships, currentId, u.id)
        })))
      } catch (e) {}
    },
    async sendRequest({ dispatch, rootState }, toUserId) {
      const user = rootState.auth.user
      if (!user) return
      try {
        await request.post('/friendships', { fromUserId: user.id, toUserId, status: 'pending', createdAt: Date.now() })

        await request.post('/notifications', {
          userId: toUserId, type: 'friend_request', fromUserId: user.id,
          fromUsername: user.nickname || user.username, postId: null, commentText: null, read: false, createdAt: Date.now()
        })
        
        await dispatch('loadAll')
      } catch (e) {}
    },
    async acceptRequest({ dispatch }, { friendshipId }) {
      try {
        await request.patch(`/friendships/${friendshipId}`, { status: 'confirmed' })
        await dispatch('loadAll')
      } catch (e) {}
    },
    async rejectRequest({ dispatch }, friendshipId) {
      try { await request.delete(`/friendships/${friendshipId}`); await dispatch('loadAll') } catch (e) {}
    },
    async remove({ dispatch, rootState }, userId) {
      const currentId = rootState.auth.user?.id
      if (!currentId) return
      try {
        const friendships = await request.get('/friendships')
        const toRemove = friendships.find(f =>
          f.status === 'confirmed' && ((f.fromUserId === currentId && f.toUserId === userId) || (f.fromUserId === userId && f.toUserId === currentId))
        )
        if (toRemove) await request.delete(`/friendships/${toRemove.id}`)
        await dispatch('loadAll')
      } catch (e) {}
    },
    async cancelRequest({ dispatch, rootState }, toUserId) {
      const currentId = rootState.auth.user?.id
      if (!currentId) return
      try {
        const friendships = await request.get('/friendships')
        const toRemove = friendships.find(f => f.fromUserId === currentId && f.toUserId === toUserId && f.status === 'pending')
        if (toRemove) await request.delete(`/friendships/${toRemove.id}`)
        await dispatch('loadAll')
      } catch (e) {}
    }
  }
}

function getFriendshipStatus(friendships, userId1, userId2) {
  if (!userId1 || userId1 === userId2) return !userId1 ? 'none' : 'self'
  const f = friendships.find(f =>
    (f.fromUserId === userId1 && f.toUserId === userId2) || (f.fromUserId === userId2 && f.toUserId === userId1)
  )
  if (!f) return 'none'
  if (f.status === 'confirmed') return 'friends'
  return f.fromUserId === userId1 ? 'sent' : 'pending'
}
