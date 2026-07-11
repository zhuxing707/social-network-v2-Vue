<template>
  <el-menu
    mode="horizontal"
    :ellipsis="false"
    :default-active="currentRoute"
    :style="navStyle"
    router
  >
    <div style="display:flex;align-items:center;padding:0 16px;font-weight:700;font-size:1.1rem;color:var(--el-color-primary);">
      🌐 SocialNet
    </div>
    <el-menu-item index="/">
      <el-icon><HomeFilled /></el-icon>
      <template #title>首页</template>
    </el-menu-item>
    <el-menu-item index="/friends">
      <el-icon><UserFilled /></el-icon>
      <template #title>好友</template>
    </el-menu-item>
    <el-menu-item index="/notifications">
      <el-icon><BellFilled /></el-icon>
      <template #title>
        通知
        <el-badge v-if="unreadCount > 0" :value="unreadCount > 99 ? '99+' : unreadCount" :max="99" style="margin-left:4px;" />
      </template>
    </el-menu-item>
    <el-menu-item index="/profile">
      <el-icon><User /></el-icon>
      <template #title>我的</template>
    </el-menu-item>
    <el-menu-item index="/about">
      <el-icon><InfoFilled /></el-icon>
      <template #title>关于</template>
    </el-menu-item>

    <div style="margin-left:auto;display:flex;align-items:center;padding:0 16px;gap:8px;">
      <el-avatar :size="28" style="border:2px solid var(--el-color-primary-light-5);">
        {{ displayName.charAt(0).toUpperCase() }}
      </el-avatar>
      <span style="font-size:0.85rem;color:var(--el-text-color-primary);font-weight:500;">{{ displayName }}</span>
      <el-button text size="small" style="margin-left:4px;" @click="handleLogout">退出</el-button>
    </div>
  </el-menu>
</template>

<script>
import {
  HomeFilled, UserFilled, BellFilled, User, InfoFilled
} from '@element-plus/icons-vue'

export default {
  name: 'NavBar',
  components: {
    HomeFilled, UserFilled, BellFilled, User, InfoFilled
  },
  data() {
    return {
      navStyle: 'position:fixed;top:0;left:0;right:0;z-index:1000;border-bottom:1px solid var(--el-border-color-light);box-shadow:0 1px 4px rgba(0,0,0,0.06);'
    }
  },
  computed: {
    currentRoute() { return this.$route.path },
    unreadCount() { return this.$store.getters['notifications/unreadCount'] },
    displayName() { return this.$store.getters['auth/displayName'] }
  },
  created() { this.$store.dispatch('notifications/load') },
  methods: {
    handleLogout() {
      this.$store.dispatch('auth/logout')
      this.$router.push('/login')
    }
  }
}
</script>
