<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const username = ref('')
const password = ref('')
const loading = ref(false)

async function handleLogin() {
  loading.value = true
  // TODO: 调用登录 API
  router.push('/')
}
</script>

<template>
  <div class="login-page">
    <div class="login-card">
      <h1>ZJLNG ERP</h1>
      <form @submit.prevent="handleLogin">
        <div class="form-group">
          <label>用户名</label>
          <input v-model="username" type="text" />
        </div>
        <div class="form-group">
          <label>密码</label>
          <input v-model="password" type="password" />
        </div>
        <button type="submit" :disabled="loading">
          {{ loading ? '登录中...' : '登录' }}
        </button>
      </form>
    </div>
  </div>
</template>

<style lang="scss" scoped>
@use '@/styles/variables' as *;

.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
}

.login-card {
  background: white;
  padding: $spacing-xl;
  border-radius: $radius-md;
  width: 360px;

  h1 {
    text-align: center;
    margin-bottom: $spacing-lg;
    color: $primary;
  }
}

.form-group {
  margin-bottom: $spacing-md;

  label {
    display: block;
    margin-bottom: $spacing-xs;
    color: $gray-700;
  }

  input {
    width: 100%;
    padding: $spacing-sm $spacing-md;
    border: 1px solid $gray-200;
    border-radius: $radius-sm;
    font-size: $font-size-md;
  }
}

button {
  width: 100%;
  padding: $spacing-sm $spacing-md;
  background: $primary;
  color: white;
  border: none;
  border-radius: $radius-sm;
  cursor: pointer;
  font-size: $font-size-md;

  &:disabled {
    opacity: 0.6;
  }
}
</style>
