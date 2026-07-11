<template>
  <div class="page-wrap">
    <!-- Post Creator -->
    <el-card shadow="never" class="creator-card">
      <div style="display:flex;align-items:center;gap:10px;">
        <el-avatar :size="40" class="avatar-border">{{ displayName.charAt(0).toUpperCase() }}</el-avatar>
        <el-input
          v-model="newContent"
          placeholder="分享你的想法..."
          @focus="expanded = true"
          clearable
        />
      </div>

      <transition name="fade-slide">
        <div v-if="expanded" style="margin-top:12px;padding-top:12px;border-top:1px solid var(--el-border-color-light);">
          <ImageUploader v-model="newImage" placeholder="点击选择图片" :maxSizeMB="3" />
          
          <el-alert v-if="$store.state.posts.error" :title="$store.state.posts.error" type="error" show-icon :closable="true" style="margin-bottom:8px;font-size:0.85rem;" />
          
          <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:12px;">
            <el-button @click="cancelPost">取消</el-button>
            <el-button type="primary" :disabled="!newContent && !newImage" @click="submitPost" class="btn-gradient">发 布</el-button>
          </div>
        </div>
      </transition>
    </el-card>

    <!-- Loading -->
    <el-skeleton v-if="$store.state.posts.loading" :rows="3" animated style="margin-bottom:16px;" />

    <!-- Empty -->
    <el-empty v-else-if="feedPosts.length === 0" description="还没有动态，去添加好友吧！" />

    <!-- Feed -->
    <PostCard v-for="post in feedPosts" :key="post.id" :post="post" @deleted="onDeleted" />
  </div>
</template>

<script>
import PostCard from '../components/PostCard.vue'
import ImageUploader from '../components/ImageUploader.vue'
export default {
  name: 'Home',
  components: { PostCard, ImageUploader },
  data() {
    return { expanded: false, newContent: '', newImage: '' }
  },
  computed: {
    feedPosts() { return this.$store.getters['posts/feedPosts'] },
    displayName() { return this.$store.getters['auth/displayName'] }
  },
  created() { this.$store.dispatch('posts/loadFeed') },
  methods: {
    async submitPost() {
      if (!this.newContent.trim() && !this.newImage.trim()) return
      await this.$store.dispatch('posts/publishPost', { content: this.newContent, image: this.newImage })
      this.newContent = ''
      this.newImage = ''
      this.expanded = false
    },
    cancelPost() {
      this.newContent = ''
      this.newImage = ''
      this.expanded = false
    },
    onDeleted() {}
  }
}
</script>
