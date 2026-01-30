<script setup lang="ts">
defineProps<{
  type?: 'primary' | 'secondary' | 'danger'
  disabled?: boolean
}>()
</script>

<template>
  <button class="z-button" :class="[type]" :disabled="disabled">
    <slot />
  </button>
</template>

<style lang="scss" scoped>
@use '@/styles/variables' as *;

.z-button {
  padding: $spacing-sm $spacing-md;
  border: none;
  border-radius: $radius-sm;
  cursor: pointer;
  font-size: $font-size-md;
  background: $gray-200;
  color: $gray-900;

  &.primary {
    background: $primary;
    color: white;
  }

  &.danger {
    background: $error;
    color: white;
  }

  &:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }
}
</style>
