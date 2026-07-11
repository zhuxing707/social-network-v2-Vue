<template>
  <div class="page-wrap">
    <!-- Profile Header -->
    <el-card shadow="never" class="smooth-card" style="text-align:center;">
      <el-avatar :size="80" class="avatar-border" :src="user?.avatar || ''">{{ displayName.charAt(0).toUpperCase() }}</el-avatar>
      <h2 style="margin:12px 0 0;font-size:1.4rem;">{{ displayName }}</h2>
      <p style="color:var(--el-text-color-secondary);margin:4px 0 0;font-size:0.9rem;">@{{ user?.username }}</p>
      <p v-if="user?.bio" style="margin:8px 0 0;color:#444;font-size:0.95rem;">{{ user.bio }}</p>
      <div v-if="user?.gender || user?.birthday" style="font-size:0.85rem;color:var(--el-text-color-secondary);margin-top:6px;">
        <span v-if="user?.gender">{{ genderLabel }}</span>
        <span v-if="user?.gender && user?.birthday"> · </span>
        <span v-if="user?.birthday">🎂 {{ user.birthday }}</span>
      </div>
      <el-button :type="editing ? 'default' : 'primary'" plain style="margin-top:16px;" @click="toggleEdit">
        {{ editing ? '取消编辑' : '✏️ 编辑资料' }}
      </el-button>
    </el-card>

    <!-- Edit Form -->
    <transition name="fade-slide">
      <el-card v-if="editing" shadow="never" class="smooth-card" style="margin-bottom:16px;">
        <template #header><span style="font-weight:600;">编辑个人资料</span></template>
        <el-alert v-if="saveSuccess" title="保存成功！" type="success" show-icon :closable="true" style="margin-bottom:12px;" />
        <el-form ref="formRef" :model="editForm" label-position="top">
          <el-form-item label="昵称" required>
            <el-input v-model="editForm.nickname" />
          </el-form-item>
          <el-form-item label="头像">
            <ImageUploader v-model="editForm.avatar" placeholder="点击选择头像" :maxSizeMB="2" />
          </el-form-item>
          <el-form-item label="个人简介">
            <el-input v-model="editForm.bio" type="textarea" :rows="3" maxlength="200" show-word-limit />
          </el-form-item>
          <el-form-item label="性别">
            <el-select v-model="editForm.gender" placeholder="不显示" style="width:100%;">
              <el-option label="不显示" value="" />
              <el-option label="男" value="male" />
              <el-option label="女" value="female" />
              <el-option label="其他" value="other" />
            </el-select>
          </el-form-item>
          <el-form-item label="生日">
            <el-date-picker v-model="editForm.birthday" type="date" placeholder="选择日期" style="width:100%;" value-format="YYYY-MM-DD" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" :loading="saving" class="btn-gradient" style="width:100%;" @click="saveProfile">
              {{ saving ? '保存中...' : '保存资料' }}
            </el-button>
          </el-form-item>
        </el-form>
      </el-card>
    </transition>

    <!-- My Posts -->
    <h3 class="section-title">我的动态</h3>
    <el-empty v-if="myPosts.length === 0" description="还没有发布过动态" />
    <PostCard v-for="post in myPosts" :key="post.id" :post="post" @deleted="onDeleted" />
  </div>
</template>

<script>
import PostCard from '../components/PostCard.vue'
import ImageUploader from '../components/ImageUploader.vue'
export default {
  name: 'Profile',
  components: { PostCard, ImageUploader },
  data() {
    return { editing: false, saving: false, saveSuccess: false, editForm: {} }
  },
  computed: {
    user() { return this.$store.state.auth.user },
    displayName() { return this.$store.getters['auth/displayName'] },
    myPosts() { return this.$store.getters['posts/feedPosts'].filter(p => p.userId === this.$store.getters['auth/userId']) },
    genderLabel() {
      const g = this.user?.gender
      if (g === 'male') return '♂ 男'
      if (g === 'female') return '♀ 女'
      if (g === 'other') return '其他'
      return ''
    }
  },
  created() {
    this.editForm = { ...this.$store.state.auth.user } || {}
    this.$store.dispatch('posts/loadFeed')
  },
  methods: {
    toggleEdit() {
      this.editing = !this.editing
      if (this.editing) {
        this.editForm = { ...this.$store.state.auth.user } || {}
      }
    },
    async saveProfile() {
      this.saving = true
      this.saveSuccess = false
      const ok = await this.$store.dispatch('auth/updateProfile', {
        nickname: this.editForm.nickname,
        avatar: this.editForm.avatar,
        bio: this.editForm.bio,
        gender: this.editForm.gender,
        birthday: this.editForm.birthday
      })
      this.saving = false
      if (ok) {
        this.saveSuccess = true
        setTimeout(() => { this.saveSuccess = false }, 3000)
      } else {
        this.$message.error('保存失败，请重试')
      }
    },
    onDeleted() {}
  }
}
</script>
