<template>
  <el-container style="max-width:680px;margin:0 auto;padding:20px 16px;">
    <el-input v-model="query" placeholder="搜索用户..." clearable @keyup.enter="doSearch" @clear="results = []" style="margin-bottom:20px;">
      <template #append>
        <el-button @click="doSearch">搜索</el-button>
      </template>
    </el-input>

    <el-empty v-if="searched && results.length === 0" description="未找到相关用户" />

    <el-card v-for="u in results" :key="u.id" shadow="hover" style="margin-bottom:8px;">
      <div style="display:flex;align-items:center;gap:12px;">
        <el-avatar :size="40">{{ (u.nickname || u.username).charAt(0).toUpperCase() }}</el-avatar>
        <div style="flex:1;">
          <router-link :to="`/user/${u.id}`" style="font-weight:600;text-decoration:none;color:var(--el-text-color-primary);">
            {{ u.nickname || u.username }}
          </router-link>
          <div style="font-size:0.85rem;color:var(--el-text-color-secondary);">@{{ u.username }}</div>
          <div v-if="u.bio" style="font-size:0.85rem;">{{ u.bio }}</div>
        </div>
      </div>
    </el-card>
  </el-container>
</template>

<script>
export default {
  name: 'Search',
  data() { return { query: '', results: [], searched: false } },
  created() {
    const q = this.$route.query.q
    if (q) { this.query = q; this.doSearch() }
  },
  methods: {
    async doSearch() {
      if (!this.query.trim()) { this.results = []; this.searched = false; return }
      this.searched = true
      const res = await this.$store.dispatch('users/searchUsers', this.query)
      this.results = res || []
      this.$router.replace({ query: { q: this.query } })
    }
  }
}
</script>
