<template>
  <el-container style="max-width:680px;margin:0 auto;padding:20px 16px;">
    <el-skeleton v-if="$store.state.users.loading" :rows="4" animated />
    <template v-else-if="profile">
      <el-card shadow="never" style="text-align:center;margin-bottom:16px;">
        <el-avatar :size="80">{{ profile.nickname?.charAt(0)?.toUpperCase() || profile.username?.charAt(0)?.toUpperCase() }}</el-avatar>
        <h2 style="margin:8px 0 0;">{{ profile.nickname || profile.username }}</h2>
        <p style="color:var(--el-text-color-secondary);">@{{ profile.username }}</p>
        <p v-if="profile.bio">{{ profile.bio }}</p>
        <div style="margin-top:12px;">
          <el-button v-if="friendshipStatus === 'none'" type="primary" @click="sendRequest">➕ 加好友</el-button>
          <el-tag v-else-if="friendshipStatus === 'sent'" type="warning">⏳ 已发送请求</el-tag>
          <el-tag v-else-if="friendshipStatus === 'friends'" type="success">✅ 好友</el-tag>
          <el-tag v-else-if="friendshipStatus === 'self'" type="info">👤 你自己</el-tag>
        </div>
      </el-card>
      <h3 style="margin-bottom:12px;">{{ profile.nickname || profile.username }} 的动态</h3>
      <PostCard v-for="post in userPosts" :key="post.id" :post="post" />
      <el-empty v-if="userPosts.length === 0" description="暂无动态" />
    </template>
    <el-empty v-else description="用户不存在" />
  </el-container>
</template>

<script>
import PostCard from '../components/PostCard.vue'
export default {
  name: 'UserDetail',
  components: { PostCard },
  data() { return { profile: null, friendshipStatus: 'none', userPosts: [] } },
  computed: {
    userId() { return Number(this.$route.params.userId) }
  },
  async created() {
    await this.$store.dispatch('users/loadUserProfile', this.userId)
    this.profile = this.$store.state.users.userProfile
    if (this.profile) {
      const currentId = this.$store.getters['auth/userId']
      if (currentId === this.userId) { this.friendshipStatus = 'self' }
      else if (currentId) {
        await this.$store.dispatch('friends/loadAll')
        const friendList = this.$store.state.friends.friendList || []
        this.friendshipStatus = friendList.some(f => f.id === this.userId) ? 'friends' : 'none'
      }
      const allPosts = this.$store.getters['posts/feedPosts']
      this.userPosts = allPosts.filter(p => p.userId === this.userId)
      if (this.userPosts.length === 0) {
        await this.$store.dispatch('posts/loadFeed')
        this.userPosts = this.$store.getters['posts/feedPosts'].filter(p => p.userId === this.userId)
      }
    }
  },
  methods: {
    async sendRequest() {
      await this.$store.dispatch('friends/sendRequest', this.userId)
      this.friendshipStatus = 'sent'
      this.$message.success('好友请求已发送')
    }
  }
}
</script>
