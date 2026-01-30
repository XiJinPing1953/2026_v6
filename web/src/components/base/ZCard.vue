<script setup lang="ts">
defineProps<{
  title?: string
}>()
</script>

<template>
  <div class="z-card">
    <div v-if="title" class="z-card-header">{{ title }}</div>
    <div class="z-card-body">
      <slot />
    </div>
  </div>
</template>

<style lang="scss" scoped>
@use '@/styles/variables' as *;

.z-card {
  background: white;
  border-radius: $radius-md;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.z-card-header {
  padding: $spacing-md;
  border-bottom: 1px solid $gray-200;
  font-weight: 500;
}

.z-card-body {
  padding: $spacing-md;
}
</style>
