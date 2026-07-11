<template>
  <el-container style="max-width:680px;margin:0 auto;padding:20px 16px;">
    <el-skeleton v-if="$store.state.posts.loading" :rows="4" animated />
    <template v-else-if="post">
      <el-card shadow="never">
        <template #header>
          <div style="display:flex;align-items:center;justify-content:space-between;">
            <div style="display:flex;align-items:center;gap:8px;">
              <el-avatar :size="36">{{ post.username?.charAt(0)?.toUpperCase() }}</el-avatar>
              <div>
                <router-link :to="`/user/${post.userId}`" style="font-weight:600;text-decoration:none;color:var(--el-text-color-primary);">
                  {{ post.username }}
                </router-link>
                <div style="font-size:0.8rem;color:var(--el-text-color-secondary);">{{ formatTime(post.createdAt) }}</div>
              </div>
            </div>
            <el-button v-if="isOwner" type="danger" text @click="deletePost">删除</el-button>
          </div>
        </template>
        <p v-if="post.content" style="white-space:pre-wrap;line-height:1.6;">{{ post.content }}</p>
        <el-image v-if="post.image" :src="post.image" fit="contain" style="width:100%;max-height:400px;margin-top:10px;border-radius:8px;background:#f0f0f0;" />
        
        <div style="padding:8px 0;color:var(--el-text-color-secondary);font-size:0.85rem;display:flex;gap:12px;">
          <span>❤️ {{ likeCount }}</span>
          <span>💬 {{ commentCount }}</span>
        </div>

        <el-divider style="margin:0;" />
        <div style="display:flex;">
          <el-button :type="isLiked ? 'danger' : 'default'" text style="flex:1;" @click="toggleLike">
            {{ isLiked ? '❤️' : '🤍' }} 赞
          </el-button>
          <el-button text style="flex:1;" @click="focusComment">
            💬 评论
          </el-button>
        </div>
      </el-card>

      <!-- Comments -->
      <el-card shadow="never" style="margin-top:16px;">
        <template #header><span>评论 ({{ commentCount }})</span></template>
        <div v-if="post.comments.length === 0" style="text-align:center;padding:20px;color:var(--el-text-color-secondary);font-size:0.9rem;">暂无评论</div>
        <div v-for="c in post.comments" :key="c.id" style="display:flex;gap:8px;margin-bottom:12px;">
          <el-avatar :size="32">{{ c.username?.charAt(0)?.toUpperCase() || '?' }}</el-avatar>
          <div style="flex:1;">
            <span style="font-weight:600;font-size:0.85rem;">{{ c.username }}</span>
            <span style="margin-left:6px;font-size:0.9rem;">{{ c.content }}</span>
            <div style="font-size:0.75rem;color:var(--el-text-color-secondary);">{{ formatTime(c.createdAt) }}</div>
          </div>
        </div>
        <el-divider />
        <div style="display:flex;gap:8px;">
          <el-input v-model="newComment" placeholder="写评论..." @keyup.enter="submitComment" />
          <el-button type="primary" :disabled="!newComment.trim()" @click="submitComment">发送</el-button>
        </div>
      </el-card>
    </template>
    <el-empty v-else description="动态不存在" />
  </el-container>
</template>

<script>
export default {
  name: 'PostDetail',
  data() {
    return { post: null, newComment: '' }
  },
  computed: {
    postId() { return Number(this.$route.params.postId) },
    isOwner() { return this.post && this.$store.getters['auth/userId'] === this.post.userId },
    isLiked() { return this.post && this.post.likes?.includes(this.$store.getters['auth/userId']) },
    likeCount() { return this.post?.likes?.length || 0 },
    commentCount() { return this.post?.comments?.length || 0 }
  },
  async created() {
    await this.$store.dispatch('posts/loadPost', this.postId)
    this.post = this.$store.state.posts.currentPost
  },
  methods: {
    async toggleLike() {
      await this.$store.dispatch('posts/toggleLike', this.postId)
      this.post = { ...this.$store.state.posts.currentPost }
    },
    async submitComment() {
      if (!this.newComment.trim()) return
      await this.$store.dispatch('posts/addComment', { postId: this.postId, content: this.newComment })
      this.newComment = ''
      this.post = { ...this.$store.state.posts.currentPost }
    },
    focusComment() {
      // scroll to comment section
    },
    async deletePost() {
      await this.$store.dispatch('posts/deletePost', this.postId)
      this.$message.success('删除成功')
      this.$router.push('/')
    },
    formatTime(ts) {
      const diff = Date.now() - ts
      if (diff < 60000) return '刚刚'
      if (diff < 3600000) return Math.floor(diff / 60000) + ' 分钟前'
      if (diff < 86400000) return Math.floor(diff / 3600000) + ' 小时前'
      if (diff < 259200000) return Math.floor(diff / 86400000) + ' 天前'
      const d = new Date(ts)
      return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2,'0') + '-' + String(d.getDate()).padStart(2,'0')
    }
  }
}
</script>
