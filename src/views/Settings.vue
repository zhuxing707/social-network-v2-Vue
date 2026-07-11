<template>
  <el-container style="max-width:680px;margin:0 auto;padding:20px 16px;">
    <el-card shadow="never">
      <template #header><span style="font-size:1.2rem;font-weight:600;">⚙️ 账号设置</span></template>
      
      <el-form label-position="top">
        <el-form-item label="当前账号">
          <el-input :model-value="$store.getters['auth/displayName']" disabled>
            <template #prepend>@{{ $store.getters['auth/username'] }}</template>
          </el-input>
        </el-form-item>
        <el-form-item label="密码管理">
          <el-alert title="密码修改功能请使用注册时的密码登录。" type="info" show-icon :closable="false" />
        </el-form-item>
        <el-divider />
        <el-button type="danger" plain @click="logout">退出登录</el-button>
      </el-form>
    </el-card>
  </el-container>
</template>

<script>
export default {
  name: 'Settings',
  methods: {
    logout() {
      this.$store.dispatch('auth/logout')
      this.$router.push('/login')
    }
  }
}
</script>
