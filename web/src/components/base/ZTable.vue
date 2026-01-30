<script setup lang="ts">
defineProps<{
  columns: { key: string; title: string }[]
  data: Record<string, any>[]
}>()
</script>

<template>
  <table class="z-table">
    <thead>
      <tr>
        <th v-for="col in columns" :key="col.key">{{ col.title }}</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="(row, i) in data" :key="i">
        <td v-for="col in columns" :key="col.key">{{ row[col.key] }}</td>
      </tr>
    </tbody>
  </table>
</template>

<style lang="scss" scoped>
@use '@/styles/variables' as *;

.z-table {
  width: 100%;
  border-collapse: collapse;

  th, td {
    padding: $spacing-sm $spacing-md;
    text-align: left;
    border-bottom: 1px solid $gray-200;
  }

  th {
    background: $gray-100;
    font-weight: 500;
  }
}
</style>
