<script setup lang="ts">
defineProps<{
  visible: boolean
  title?: string
}>()

defineEmits<{
  close: []
}>()
</script>

<template>
  <Teleport to="body">
    <div v-if="visible" class="z-modal-mask" @click.self="$emit('close')">
      <div class="z-modal">
        <div class="z-modal-header">
          <span>{{ title }}</span>
          <button @click="$emit('close')">×</button>
        </div>
        <div class="z-modal-body">
          <slot />
        </div>
      </div>
    </div>
  </Teleport>
</template>

<style lang="scss" scoped>
@use '@/styles/variables' as *;

.z-modal-mask {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
}

.z-modal {
  background: white;
  border-radius: $radius-md;
  min-width: 400px;
  max-width: 90vw;
}

.z-modal-header {
  padding: $spacing-md;
  border-bottom: 1px solid $gray-200;
  display: flex;
  justify-content: space-between;

  button {
    background: none;
    border: none;
    font-size: 20px;
    cursor: pointer;
  }
}

.z-modal-body {
  padding: $spacing-md;
}
</style>
