<script setup lang="ts">
defineProps<{
  modelValue?: string
  options: { label: string; value: string }[]
}>()

defineEmits<{
  'update:modelValue': [value: string]
}>()
</script>

<template>
  <select
    class="z-select"
    :value="modelValue"
    @change="$emit('update:modelValue', ($event.target as HTMLSelectElement).value)"
  >
    <option v-for="opt in options" :key="opt.value" :value="opt.value">
      {{ opt.label }}
    </option>
  </select>
</template>

<style lang="scss" scoped>
@use '@/styles/variables' as *;

.z-select {
  width: 100%;
  padding: $spacing-sm $spacing-md;
  border: 1px solid $gray-200;
  border-radius: $radius-sm;
  font-size: $font-size-md;
  background: white;
}
</style>
