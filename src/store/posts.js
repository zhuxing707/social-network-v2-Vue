import request from '../utils/request'

export default {
  namespaced: true,
  state: () => ({
    posts: [],
    currentPost: null,
    loading: false,
    error: ''
  }),
  getters: {
    feedPosts: state => {
      return [...state.posts].sort((a, b) => b.createdAt - a.createdAt)
    }
  },
  mutations: {
    SET_POSTS(state, posts) { state.posts = posts },
    SET_CURRENT_POST(state, post) { state.currentPost = post },
    ADD_POST(state, post) { state.posts.unshift(post) },
    REMOVE_POST(state, postId) { state.posts = state.posts.filter(p => p.id !== postId) },
    UPDATE_POST_LIKES(state, { postId, likes }) {
      const p = state.posts.find(x => x.id === postId)
      if (p) p.likes = likes
      if (state.currentPost && state.currentPost.id === postId) state.currentPost.likes = likes
    },
    ADD_COMMENT(state, { postId, comment }) {
      const p = state.posts.find(x => x.id === postId)
      if (p) { if (!p.comments) p.comments = []; p.comments.push(comment) }
      if (state.currentPost && state.currentPost.id === postId) {
        if (!state.currentPost.comments) state.currentPost.comments = []
        state.currentPost.comments.push(comment)
      }
    },
    SET_LOADING(state, v) { state.loading = v },
    SET_ERROR(state, msg) { state.error = msg }
  },
  actions: {
    async loadFeed({ commit, rootState }) {
      commit('SET_LOADING', true)
      try {
        const user = rootState.auth.user
        if (!user) { commit('SET_POSTS', []); return }

        // Batch: load all resources upfront
        const [allUsers, allFriendships, allPosts, allLikes, allComments] = await Promise.all([
          request.get('/users'),
          request.get('/friendships'),
          request.get('/posts'),
          request.get('/likes'),
          request.get('/comments')
        ])

        const friendIds = allFriendships
          .filter(f => f.status === 'confirmed' && (f.fromUserId === user.id || f.toUserId === user.id))
          .map(f => f.fromUserId === user.id ? f.toUserId : f.fromUserId)

        const visibleIds = [...new Set([user.id, ...friendIds])]
        const visiblePosts = allPosts.filter(p => visibleIds.includes(p.userId))

        const userMap = {}
        allUsers.forEach(u => { userMap[u.id] = u })

        const enriched = visiblePosts.map(post => {
          const u = userMap[post.userId] || {}
          const postLikes = allLikes.filter(l => l.postId === post.id)
          const postComments = allComments.filter(c => c.postId === post.id).sort((a, b) => a.createdAt - b.createdAt)
          return {
            ...post,
            username: u.nickname || u.username || '未知',
            avatar: u.avatar || '',
            likes: postLikes.map(l => l.userId),
            comments: postComments
          }
        })
        commit('SET_POSTS', enriched)
      } catch (e) {
        commit('SET_ERROR', '加载动态失败')
      } finally {
        commit('SET_LOADING', false)
      }
    },
    async loadPost({ commit }, postId) {
      commit('SET_LOADING', true)
      try {
        const [post, allUsers, allLikes, allComments] = await Promise.all([
          request.get(`/posts/${postId}`),
          request.get('/users'),
          request.get('/likes'),
          request.get('/comments')
        ])
        const u = allUsers.find(x => x.id === post.userId) || {}
        const postLikes = allLikes.filter(l => l.postId === post.id)
        const postComments = allComments.filter(c => c.postId === post.id).sort((a, b) => a.createdAt - b.createdAt)
        commit('SET_CURRENT_POST', {
          ...post,
          username: u.nickname || u.username || '未知',
          avatar: u.avatar || '',
          likes: postLikes.map(l => l.userId),
          comments: postComments
        })
      } catch (e) {
        commit('SET_ERROR', '加载动态详情失败')
      } finally {
        commit('SET_LOADING', false)
      }
    },
    async publishPost({ commit, rootState }, { content, image }) {
      commit('SET_ERROR', '')
      const user = rootState.auth.user
      if (!user) { commit('SET_ERROR', '请先登录'); return null }
      try {
        const res = await request.post('/posts', {
          userId: user.id, content: content || '', image: image || '', createdAt: Date.now()
        })
        commit('ADD_POST', {
          ...res, username: user.nickname || user.username, avatar: user.avatar || '', likes: [], comments: []
        })
        return res
      } catch (e) { commit('SET_ERROR', '发布失败'); return null }
    },
    async deletePost({ commit, rootState }, postId) {
      const user = rootState.auth.user
      if (!user) return false
      try {
        const post = await request.get(`/posts/${postId}`)
        if (post.userId !== user.id) return false
        await request.delete(`/posts/${postId}`)
        const [likes, comments] = await Promise.all([
          request.get('/likes', { params: { postId } }),
          request.get('/comments', { params: { postId } })
        ])
        await Promise.all([...likes.map(l => request.delete(`/likes/${l.id}`)), ...comments.map(c => request.delete(`/comments/${c.id}`))])
        commit('REMOVE_POST', postId)
        return true
      } catch (e) { return false }
    },
    async toggleLike({ commit, rootState }, postId) {
      const user = rootState.auth.user
      if (!user) return
      try {
        const existing = await request.get('/likes', { params: { postId, userId: user.id } })
        if (existing.length > 0) {
          await request.delete(`/likes/${existing[0].id}`)
        } else {
          await request.post('/likes', { postId, userId: user.id, createdAt: Date.now() })
          const post = await request.get(`/posts/${postId}`)
          if (post.userId !== user.id) {
            await request.post('/notifications', {
              userId: post.userId, type: 'like', fromUserId: user.id,
              fromUsername: user.nickname || user.username, postId, commentText: null, read: false, createdAt: Date.now()
            })
          }
        }
        const updatedLikes = await request.get('/likes', { params: { postId } })
        commit('UPDATE_POST_LIKES', { postId, likes: updatedLikes.map(l => l.userId) })
      } catch (e) {}
    },
    async addComment({ commit, rootState }, { postId, content }) {
      const user = rootState.auth.user
      if (!user || !content.trim()) return
      try {
        const res = await request.post('/comments', { postId, userId: user.id, content: content.trim(), createdAt: Date.now() })
        
        commit('ADD_COMMENT', { postId, comment: { ...res, username: user.nickname || user.username, avatar: user.avatar || '' } })

        const post = await request.get(`/posts/${postId}`)
        if (post.userId !== user.id) {
          await request.post('/notifications', {
            userId: post.userId, type: 'comment', fromUserId: user.id,
            fromUsername: user.nickname || user.username, postId, commentText: content.trim(), read: false, createdAt: Date.now()
          })
        }
      } catch (e) {}
    }
  }
}
