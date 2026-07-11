<template>
  <div class="page-wrap">
    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:20px;">
      <h1 style="margin:0;font-size:1.4rem;">🔔 通知</h1>
      <div style="display:flex;gap:8px;">
        <el-button v-if="items.length > 0" size="small" @click="markAllRead">全部已读</el-button>
        <el-popconfirm v-if="items.length > 0" title="确定清除所有通知？" @confirm="clearAll">
          <template #reference>
            <el-button size="small" type="danger" plain>清除全部</el-button>
          </template>
        </el-popconfirm>
      </div>
    </div>

    <el-skeleton v-if="$store.state.notifications.loading" :rows="4" animated />

    <el-empty v-else-if="items.length === 0" description="还没有通知" />

    <el-card
      v-for="n in items"
      :key="n.id"
      :shadow="n.read ? 'never' : 'light'"
      class="notif-card"
      :class="{ unread: !n.read }"
      @click="onClick(n)"
    >
      <div style="display:flex;align-items:flex-start;gap:12px;">
        <div style="font-size:1.3rem;flex-shrink:0;width:36px;text-align:center;">
          <span v-if="n.type === 'like'">❤️</span>
          <span v-else-if="n.type === 'comment'">💬</span>
          <span v-else-if="n.type === 'friend_request'">👋</span>
          <span v-else-if="n.type === 'friend_accepted'">✅</span>
          <span v-else>🔔</span>
        </div>
        <div style="flex:1;">
          <div style="font-size:0.95rem;line-height:1.5;">
            <strong>{{ n.fromUsername }}</strong>
            <template v-if="n.type === 'like'"> 赞了你的动态</template>
            <template v-else-if="n.type === 'comment'"> 评论了你的动态：{{ n.commentText }}</template>
            <template v-else-if="n.type === 'friend_request'"> 请求添加你为好友</template>
            <template v-else-if="n.type === 'friend_accepted'"> 接受了你的好友请求</template>
          </div>
          <div style="font-size:0.8rem;color:var(--el-text-color-secondary);margin-top:4px;">{{ formatTime(n.createdAt) }}</div>
        </div>
        <div v-if="!n.read" style="width:8px;height:8px;border-radius:50%;background:var(--el-color-primary);flex-shrink:0;margin-top:6px;"></div>
      </div>
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'Notifications',
  computed: {
    items() { return this.$store.state.notifications.items }
  },
  created() { this.$store.dispatch('notifications/load') },
  methods: {
    onClick(n) {
      if (!n.read) this.$store.dispatch('notifications/markRead', n.id)
    },
    markAllRead() { this.$store.dispatch('notifications/markAllRead') },
    clearAll() { this.$store.dispatch('notifications/clearAll') },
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
