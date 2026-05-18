<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getPeopleById, getRandomPerson } from '@/api/people'
import type { PeopleRead } from '@/client'
import PeopleCard from '@/components/PeopleCard.vue'

const route = useRoute()
const person = ref<PeopleRead | null>(null)
const isLoading = ref(true)
const error = ref<string | null>(null)

async function fetchPerson() {
  isLoading.value = true
  error.value = null
  try {
    const isRandom = route.path === '/random'
    person.value = isRandom
      ? await getRandomPerson()
      : await getPeopleById(Number(route.params.people_id))
  } catch {
    error.value = 'Пользователь не найден'
  } finally {
    isLoading.value = false
  }
}

onMounted(fetchPerson)
</script>

<template>
  <div class="container">
    <router-link to="/" class="back">← Назад к списку</router-link>

    <div v-if="isLoading" class="loading">Загрузка...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <PeopleCard v-else-if="person" :person="person" />
  </div>
</template>

<style scoped>
.container {
  margin: 0 auto;
  max-width: 600px;
  padding: 2rem 1rem;
}

.back {
  display: inline-block;
  margin-bottom: 1.5rem;
  color: #6366f1;
  text-decoration: none;
  font-weight: 500;
}

.back:hover {
  text-decoration: underline;
}

.loading,
.error {
  text-align: center;
  padding: 2rem;
  color: #6b7280;
}

.error {
  color: #dc2626;
}
</style>
