<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { fetchExternalPeoples, getPeoplesPaginated } from '@/api/people'
import type { PeopleRead } from '@/client'
import PeoplesCountForm from '@/components/PeoplesCountForm.vue'
import PeoplesTable from '@/components/PeoplesTable.vue'
import { toast } from 'vue3-toastify'

const peoples = ref<PeopleRead[]>([])
const isLoading = ref(false)
const nextCursor = ref<string | null>(null)
const prevCursor = ref<string | null>(null)
const cursorHistory = ref<(string | null)[]>([])

async function loadPage(cursor: string | null = null) {
  isLoading.value = true
  try {
    const data = await getPeoplesPaginated(cursor)
    peoples.value = data.items
    nextCursor.value = data.nextCursor
    if (cursor !== null) {
      prevCursor.value = cursor
    } else {
      prevCursor.value = null
    }
  } finally {
    isLoading.value = false
  }
}

function goNext() {
  if (nextCursor.value) {
    cursorHistory.value.push(prevCursor.value)
    loadPage(nextCursor.value)
  }
}

function goPrev() {
  if (cursorHistory.value.length > 0) {
    cursorHistory.value.pop()
    const prev =
      cursorHistory.value.length > 0 ? cursorHistory.value[cursorHistory.value.length - 1] : null
    loadPage(prev)
  }
}

async function handleFetch(count: number) {
  isLoading.value = true
  try {
    await fetchExternalPeoples(count)
    toast.success(`${count} пользователь загружен!`)
    resetPagination()
    await loadPage()
  } finally {
    isLoading.value = false
  }
}

function resetPagination() {
  nextCursor.value = null
  prevCursor.value = null
  cursorHistory.value = []
}

onMounted(() => loadPage())
</script>

<template>
  <div class="container">
    <PeoplesCountForm @fetch="handleFetch" :is-loading="isLoading" />
    <PeoplesTable :peoples="peoples" :is-loading="isLoading" />
    <div class="pagination">
      <button class="nav-btn" :disabled="prevCursor === null" @click="goPrev">&lt;</button>
      <span class="info">
        <template v-if="prevCursor !== null || nextCursor !== null">
          {{ cursorHistory.length + 1 }}
        </template>
      </span>
      <button class="nav-btn" :disabled="nextCursor === null" @click="goNext">&gt;</button>
    </div>
  </div>
</template>

<style scoped>
.container {
  margin: 0 auto;
  max-width: 1280px;
  padding: 0 20px;
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1rem;
  margin: 1rem 0 2rem;
}

.nav-btn {
  padding: 0.4rem 1rem;
  border: 1px solid #e5e7eb;
  border-radius: 6px;
  background: #fff;
  cursor: pointer;
  font-size: 1rem;
}

.nav-btn:hover:not(:disabled) {
  background: #f3f4f6;
}

.nav-btn:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

.info {
  color: #6b7280;
  font-size: 0.875rem;
  min-width: 80px;
  text-align: center;
}
</style>
