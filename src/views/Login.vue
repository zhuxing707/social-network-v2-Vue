<template>
  <div class="auth-page">
    <el-card shadow="always" class="auth-card">
      <template #header>
        <div class="auth-header">
          <span class="auth-icon">🌐</span>
          <h1 class="auth-title">SocialNet</h1>
          <p style="color:var(--el-text-color-secondary);margin:0;">登录你的账号</p>
        </div>
      </template>

      <el-alert v-if="$store.state.auth.error" :title="$store.state.auth.error" type="error" show-icon :closable="true" style="margin-bottom:16px;" />

      <el-form ref="formRef" :model="form" label-position="top" @submit.prevent="handleLogin">
        <el-form-item label="用户名 / 邮箱" required>
          <el-input v-model="form.credential" placeholder="输入用户名或邮箱" clearable>
            <template #prefix><el-icon><User /></el-icon></template>
          </el-input>
        </el-form-item>
        <el-form-item label="密码" required>
          <el-input v-model="form.password" type="password" placeholder="输入密码" show-password>
            <template #prefix><el-icon><Lock /></el-icon></template>
          </el-input>
        </el-form-item>
        <el-form-item>
          <el-button :loading="$store.state.auth.loginLoading" native-type="submit" class="btn-gradient" style="width:100%;padding:12px;">
            {{ $store.state.auth.loginLoading ? '登录中...' : '登 录' }}
          </el-button>
        </el-form-item>
      </el-form>

      <div style="text-align:center;font-size:0.9rem;">
        没有账号？<router-link to="/register" style="font-weight:600;">立即注册</router-link>
      </div>

      <el-alert title="演示账号：alice / 123456" type="info" show-icon :closable="false" style="margin-top:16px;font-size:0.85rem;" />
    </el-card>
  </div>
</template>

<script>
import { User, Lock } from '@element-plus/icons-vue'
export default {
  name: 'Login',
  components: { User, Lock },
  data() {
    return { form: { credential: '', password: '' } }
  },
  methods: {
    async handleLogin() {
      const ok = await this.$store.dispatch('auth/login', this.form)
      if (ok) this.$router.push('/')
    }
  }
}
</script>
