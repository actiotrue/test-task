<script setup lang="ts">
import type { PeopleRead } from '@/client'

defineProps<{
  person: PeopleRead
}>()
</script>

<template>
  <div class="card">
    <div class="header">
      <span class="badge" :class="person.gender.toLowerCase()">{{ person.gender }}</span>
      <span class="id">#{{ person.id }}</span>
    </div>

    <div class="info-grid">
      <span class="label">Имя</span><span class="val">{{ person.firstName }}</span>
      <span class="label">Фамилия</span><span class="val">{{ person.lastName }}</span>
      <span class="label">Email</span><span class="val">{{ person.email }}</span>
      <span class="label">Телефон</span><span class="val">{{ person.phone }}</span>
      <span class="label">Адрес</span><span class="val">{{ person.address }}</span>
    </div>
  </div>
</template>

<style scoped>
.card {
  background: #fff;
  padding: 1.5rem;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
  max-width: 360px;
  font-family: system-ui, sans-serif;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.25rem;
}

.badge {
  border-radius: 99px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.badge.male {
  background: #e0f2fe;
  color: #0369a1;
}
.badge.female {
  background: #fce7f3;
  color: #be185d;
}
.id {
  color: #9ca3af;
  font-size: 0.875rem;
}

.info-grid {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 0.75rem 1rem;
  font-size: 0.9rem;
}

.label {
  color: #8e939e;
}
.val {
  color: #1a1a1a;
  text-align: right;
  word-break: break-word;
  font-weight: 500;
}
</style>
