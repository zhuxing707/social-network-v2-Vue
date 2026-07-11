<template>
  <div class="page-wrap">
    <h1 style="margin-bottom:20px;">👥 好友</h1>
    
    <el-tabs v-model="activeTab">
      <el-tab-pane label="🔍 搜索用户" name="search">
        <el-input v-model="searchQuery" placeholder="搜索用户名或昵称..." clearable @input="onSearch" style="margin-bottom:16px;" />
        
        <el-empty v-if="searchQuery && searchResults.length === 0 && !searching" description="未找到相关用户" />
        
        <el-card v-for="u in searchResults" :key="u.id" shadow="hover" class="smooth-card" style="margin-bottom:8px;">
          <div style="display:flex;align-items:center;justify-content:space-between;">
            <div style="display:flex;align-items:center;gap:12px;">
              <el-avatar :size="40">{{ (u.nickname || u.username).charAt(0).toUpperCase() }}</el-avatar>
              <div>
                <router-link :to="`/user/${u.id}`" style="font-weight:600;text-decoration:none;color:var(--el-text-color-primary);">
                  {{ u.nickname || u.username }}
                </router-link>
                <div style="font-size:0.85rem;color:var(--el-text-color-secondary);">@{{ u.username }}</div>
              </div>
            </div>
            <div>
              <el-button v-if="u.friendshipStatus === 'none'" type="primary" size="small" @click="sendRequest(u.id)">➕ 加好友</el-button>
              <template v-else-if="u.friendshipStatus === 'sent'">
                <el-tag type="warning" size="small">⏳ 已发送</el-tag>
                <el-button size="small" @click="cancelRequest(u.id)">撤回</el-button>
              </template>
              <template v-else-if="u.friendshipStatus === 'pending'">
                <el-button type="success" size="small" @click="acceptRequest(u)">✅ 接受</el-button>
                <el-button size="small" @click="rejectRequest(u)">❌ 拒绝</el-button>
              </template>
              <el-tag v-else-if="u.friendshipStatus === 'friends'" type="success" size="small">朋友</el-tag>
            </div>
          </div>
        </el-card>
      </el-tab-pane>

      <el-tab-pane label="👫 好友列表" name="friends">
        <el-empty v-if="friendList.length === 0" description="还没有好友，快去添加吧！" />
        <el-card v-for="u in friendList" :key="u.id" shadow="hover" class="smooth-card" style="margin-bottom:8px;">
          <div style="display:flex;align-items:center;justify-content:space-between;">
            <div style="display:flex;align-items:center;gap:12px;">
              <el-avatar :size="40">{{ (u.nickname || u.username).charAt(0).toUpperCase() }}</el-avatar>
              <div>
                <router-link :to="`/user/${u.id}`" style="font-weight:600;text-decoration:none;color:var(--el-text-color-primary);">
                  {{ u.nickname || u.username }}
                </router-link>
                <div v-if="u.bio" style="font-size:0.85rem;color:var(--el-text-color-secondary);">{{ u.bio }}</div>
              </div>
            </div>
            <el-popconfirm title="确定删除该好友？" @confirm="removeFriend(u.id)">
              <template #reference>
                <el-button type="danger" size="small" plain>移除</el-button>
              </template>
            </el-popconfirm>
          </div>
        </el-card>
      </el-tab-pane>

      <el-tab-pane label="📩 请求" name="requests">
        <h4 style="margin-bottom:12px;">收到的好友请求</h4>
        <el-empty v-if="pendingRequests.length === 0" description="暂无好友请求" />
        <el-card v-for="u in pendingRequests" :key="u.id" shadow="hover" class="smooth-card" style="margin-bottom:8px;">
          <div style="display:flex;align-items:center;justify-content:space-between;">
            <div style="display:flex;align-items:center;gap:12px;">
              <el-avatar :size="40">{{ (u.nickname || u.username).charAt(0).toUpperCase() }}</el-avatar>
              <div>
                <div style="font-weight:600;">{{ u.nickname || u.username }}</div>
                <div style="font-size:0.85rem;color:var(--el-text-color-secondary);">@{{ u.username }}</div>
              </div>
            </div>
            <div style="display:flex;gap:6px;">
              <el-button type="success" size="small" @click="acceptRequest(u)">✅ 接受</el-button>
              <el-button size="small" @click="rejectRequest(u)">❌ 拒绝</el-button>
            </div>
          </div>
        </el-card>

        <h4 style="margin:20px 0 12px;">已发送的请求</h4>
        <el-empty v-if="sentRequests.length === 0" description="暂无待确认的请求" />
        <el-card v-for="u in sentRequests" :key="u.id" shadow="hover" class="smooth-card" style="margin-bottom:8px;">
          <div style="display:flex;align-items:center;justify-content:space-between;">
            <div style="display:flex;align-items:center;gap:12px;">
              <el-avatar :size="40">{{ (u.nickname || u.username).charAt(0).toUpperCase() }}</el-avatar>
              <div>
                <div style="font-weight:600;">{{ u.nickname || u.username }}</div>
                <div style="font-size:0.85rem;color:var(--el-text-color-secondary);">@{{ u.username }} · 等待中</div>
              </div>
            </div>
            <el-button size="small" @click="cancelRequest(u.id)">撤回</el-button>
          </div>
        </el-card>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script>
export default {
  name: 'Friends',
  data() {
    return { activeTab: 'friends', searchQuery: '', searchResults: [], searching: false, searchTimer: null }
  },
  computed: {
    friendList() { return this.$store.state.friends.friendList },
    pendingRequests() { return this.$store.state.friends.pendingRequests },
    sentRequests() { return this.$store.state.friends.sentRequests }
  },
  created() { this.$store.dispatch('friends/loadAll') },
  methods: {
    onSearch() {
      clearTimeout(this.searchTimer)
      this.searchTimer = setTimeout(async () => {
        if (!this.searchQuery.trim()) { this.searchResults = []; return }
        this.searching = true
        await this.$store.dispatch('friends/search', this.searchQuery)
        this.searchResults = this.$store.state.friends.searchResults
        this.searching = false
      }, 300)
    },
    async sendRequest(id) {
      await this.$store.dispatch('friends/sendRequest', id)
      this.$message.success('好友请求已发送')
      this.onSearch()
    },
    async acceptRequest(u) {
      const fs = this.pendingRequests.find(p => p.id === u.id)
      if (fs) await this.$store.dispatch('friends/acceptRequest', { friendshipId: fs.friendshipId, fromUserId: u.id })
    },
    async rejectRequest(u) {
      const fs = this.pendingRequests.find(p => p.id === u.id)
      if (fs) await this.$store.dispatch('friends/rejectRequest', fs.friendshipId)
    },
    async cancelRequest(id) { await this.$store.dispatch('friends/cancelRequest', id); this.onSearch() },
    async removeFriend(id) { await this.$store.dispatch('friends/remove', id); this.$message.success('已删除好友') }
  }
}
</script>
