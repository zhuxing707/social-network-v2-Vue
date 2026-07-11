<template>
  <div id="app">
    <el-container style="min-height: 100vh;">
      <!-- NavBar (only when logged in) -->
      <NavBar v-if="$store.getters['auth/isLoggedIn']" />
      
      <el-main :style="{ marginTop: $store.getters['auth/isLoggedIn'] ? '60px' : '0', padding: '0' }">
        <router-view />
      </el-main>
    </el-container>
  </div>
</template>

<script>
import NavBar from './components/NavBar.vue'
export default {
  name: 'App',
  components: { NavBar },
  created() {
    this.$store.dispatch('auth/initAuth')
  }
}
</script>

<style>
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  background-color: #f0f2f5;
}
</style>
