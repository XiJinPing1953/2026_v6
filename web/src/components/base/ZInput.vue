<script setup lang="ts">
defineProps<{
  modelValue?: string
  placeholder?: string
  type?: string
}>()

defineEmits<{
  'update:modelValue': [value: string]
}>()
</script>

<template>
  <input
    class="z-input"
    :type="type || 'text'"
    :value="modelValue"
    :placeholder="placeholder"
    @input="$emit('update:modelValue', ($event.target as HTMLInputElement).value)"
  />
</template>

<style lang="scss" scoped>
@use '@/styles/variables' as *;

.z-input {
  width: 100%;
  padding: $spacing-sm $spacing-md;
  border: 1px solid $gray-200;
  border-radius: $radius-sm;
  font-size: $font-size-md;

  &:focus {
    outline: none;
    border-color: $primary;
  }
}
</style>
