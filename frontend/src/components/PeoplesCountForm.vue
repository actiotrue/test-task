<script lang="ts" setup>
import { ref } from 'vue'

const emit = defineEmits<{
  fetch: [count: number]
}>()

defineProps<{
  isLoading: boolean
}>()

const count = ref(100)

function handleSubmit() {
  if (count.value < 1 || count.value > 1000) return
  emit('fetch', count.value)
}
</script>

<template>
  <div class="form-container">
    <form @submit.prevent="handleSubmit" class="form">
      <input v-model="count" type="number" min="1" max="100" placeholder="Количество" />
      <button type="submit" :disabled="isLoading">
        {{ isLoading ? '...' : 'Загрузить' }}
      </button>
    </form>
  </div>
</template>

<style scoped>
.form-container {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 0.5rem;
}

.form {
  display: flex;
  gap: 0.5rem;
}

input {
  padding: 0.5rem;
  border: 1px solid #d1d5db;
  border-radius: 6px;
  width: 120px;
}

button {
  padding: 0.5rem 1rem;
  background: #6366f1;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
}

button:hover:not(:disabled) {
  background: #4f46e5;
}

button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>
