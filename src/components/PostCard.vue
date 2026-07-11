<template>
  <el-card shadow="hover" class="feed-card" :body-style="{ padding: 0 }">
    <!-- Header -->
    <div style="display:flex;align-items:center;justify-content:space-between;padding:14px 16px;">
      <div style="display:flex;align-items:center;gap:10px;">
        <el-avatar :size="38" class="avatar-border">{{ post.username?.charAt(0)?.toUpperCase() || '?' }}</el-avatar>
        <div>
          <router-link :to="`/user/${post.userId}`" style="font-weight:600;text-decoration:none;color:var(--el-text-color-primary);font-size:0.95rem;">
            {{ post.username }}
          </router-link>
          <div style="font-size:0.78rem;color:var(--el-text-color-secondary);margin-top:1px;">{{ formatTime(post.createdAt) }}</div>
        </div>
      </div>
      <el-popconfirm v-if="isOwner" title="确定删除这条动态？" @confirm="onDelete">
        <template #reference>
          <el-button type="danger" text size="small">🗑️</el-button>
        </template>
      </el-popconfirm>
    </div>

    <!-- Content -->
    <div style="padding:0 16px 14px;">
      <p v-if="post.content" style="white-space:pre-wrap;word-break:break-word;line-height:1.7;margin:0;font-size:0.95rem;color:#1a1a2e;">{{ post.content }}</p>
      <el-image v-if="post.image" :src="post.image" fit="contain" style="width:100%;max-height:400px;margin-top:12px;border-radius:10px;background:#f5f5f5;" @error="imgErr = true" />
    </div>

    <!-- Stats -->
    <div style="padding:4px 16px 6px;font-size:0.85rem;color:var(--el-text-color-secondary);border-top:1px solid var(--el-border-color-lighter);display:flex;gap:16px;">
      <span>❤️ {{ likeCount }}</span>
      <span>💬 {{ commentCount }}</span>
    </div>

    <!-- Actions -->
    <div class="action-bar">
      <el-button :type="isLiked ? 'danger' : 'default'" text class="action-btn" @click="onLike">
        {{ isLiked ? '❤️' : '🤍' }} 赞
      </el-button>
      <el-button text class="action-btn" @click="toggleComments">
        💬 评论
      </el-button>
      <router-link :to="`/post/${post.id}`" style="flex:1;text-decoration:none;">
        <el-button text class="action-btn" style="width:100%;">🔗 详情</el-button>
      </router-link>
    </div>

    <!-- Comments -->
    <transition name="fade-slide">
      <div v-if="showComments" class="comment-section">
        <div v-if="(post.comments || []).length === 0" style="text-align:center;padding:12px 0;font-size:0.9rem;color:var(--el-text-color-secondary);">暂无评论</div>
        <div v-for="c in post.comments" :key="c.id" style="display:flex;gap:8px;margin-bottom:10px;">
          <el-avatar :size="28">{{ c.username?.charAt(0)?.toUpperCase() || '?' }}</el-avatar>
          <div style="flex:1;">
            <span style="font-weight:600;font-size:0.85rem;">{{ c.username }}</span>
            <span style="margin-left:4px;font-size:0.9rem;">{{ c.content }}</span>
            <div style="font-size:0.75rem;color:var(--el-text-color-secondary);margin-top:2px;">{{ formatTime(c.createdAt) }}</div>
          </div>
        </div>
        <div style="display:flex;gap:8px;margin-top:8px;">
          <el-input v-model="newComment" size="small" placeholder="写评论..." @keyup.enter="submitComment" />
          <el-button type="primary" size="small" :disabled="!newComment.trim()" @click="submitComment">发送</el-button>
        </div>
      </div>
    </transition>
  </el-card>
</template>

<script>
export default {
  name: 'PostCard',
  props: { post: { type: Object, required: true } },
  emits: ['deleted'],
  data() { return { showComments: false, newComment: '', imgErr: false } },
  computed: {
    isOwner() { return this.post?.userId === this.$store.getters['auth/userId'] },
    isLiked() { return this.post?.likes?.includes(this.$store.getters['auth/userId']) },
    likeCount() { return this.post?.likes?.length || 0 },
    commentCount() { return (this.post?.comments || []).length || 0 }
  },
  methods: {
    onLike() { this.$store.dispatch('posts/toggleLike', this.post.id) },
    toggleComments() { this.showComments = !this.showComments },
    async submitComment() {
      if (!this.newComment.trim()) return
      await this.$store.dispatch('posts/addComment', { postId: this.post.id, content: this.newComment })
      this.newComment = ''
    },
    async onDelete() {
      const ok = await this.$store.dispatch('posts/deletePost', this.post.id)
      if (ok) { this.$message.success('删除成功'); this.$emit('deleted', this.post.id) }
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
