<script setup lang="ts">
</script>

<template>
  <div class="dashboard">
    <header class="header">
      <h1>ZJLNG ERP</h1>
      <span>工作台</span>
    </header>
    <main class="main">
      <p>欢迎使用 ZJLNG ERP 系统</p>
    </main>
  </div>
</template>

<style lang="scss" scoped>
@use '@/styles/variables' as *;

.dashboard {
  min-height: 100vh;
}

.header {
  background: white;
  padding: $spacing-md $spacing-lg;
  display: flex;
  align-items: center;
  gap: $spacing-lg;
  border-bottom: 1px solid $gray-200;

  h1 {
    color: $primary;
    font-size: $font-size-lg;
  }
}

.main {
  padding: $spacing-lg;
}
</style>
