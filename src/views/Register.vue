<template>
  <div class="auth-page">
    <el-card shadow="always" class="auth-card">
      <template #header>
        <div class="auth-header">
          <span class="auth-icon">🌐</span>
          <h1 class="auth-title">SocialNet</h1>
          <p style="color:var(--el-text-color-secondary);margin:0;">创建新账号</p>
        </div>
      </template>

      <el-alert v-if="$store.state.auth.error" :title="$store.state.auth.error" type="error" show-icon :closable="true" style="margin-bottom:16px;" />
      <el-alert v-if="passwordError" :title="passwordError" type="warning" show-icon :closable="true" style="margin-bottom:16px;" />

      <el-form ref="formRef" :model="form" label-position="top" @submit.prevent="handleRegister">
        <el-form-item label="用户名" required>
          <el-input v-model="form.username" placeholder="3-20个字符" minlength="3">
            <template #prefix><el-icon><User /></el-icon></template>
          </el-input>
        </el-form-item>
        <el-form-item label="邮箱" required>
          <el-input v-model="form.email" type="email" placeholder="example@email.com">
            <template #prefix><el-icon><Message /></el-icon></template>
          </el-input>
        </el-form-item>
        <el-form-item label="昵称">
          <el-input v-model="form.nickname" placeholder="你的显示名称" />
        </el-form-item>
        <el-form-item label="密码" required>
          <el-input v-model="form.password" type="password" placeholder="至少6个字符" show-password minlength="6">
            <template #prefix><el-icon><Lock /></el-icon></template>
          </el-input>
        </el-form-item>
        <el-form-item label="确认密码" required>
          <el-input v-model="confirmPassword" type="password" placeholder="再次输入密码" show-password />
        </el-form-item>
        <el-form-item>
          <el-button :loading="$store.state.auth.registerLoading" native-type="submit" class="btn-gradient" style="width:100%;padding:12px;">
            {{ $store.state.auth.registerLoading ? '注册中...' : '注 册' }}
          </el-button>
        </el-form-item>
      </el-form>

      <div style="text-align:center;font-size:0.9rem;">
        已有账号？<router-link to="/login" style="font-weight:600;">立即登录</router-link>
      </div>
    </el-card>
  </div>
</template>

<script>
import { User, Message, Lock } from '@element-plus/icons-vue'
export default {
  name: 'Register',
  components: { User, Message, Lock },
  data() {
    return {
      form: { username: '', email: '', nickname: '', password: '' },
      confirmPassword: ''
    }
  },
  computed: {
    passwordError() {
      if (this.confirmPassword && this.form.password !== this.confirmPassword) return '两次密码不一致'
      return ''
    }
  },
  methods: {
    async handleRegister() {
      if (this.form.password !== this.confirmPassword) return
      const ok = await this.$store.dispatch('auth/register', this.form)
      if (ok) this.$router.push('/')
    }
  }
}
</script>
