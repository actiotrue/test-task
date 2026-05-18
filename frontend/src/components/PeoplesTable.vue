<script setup lang="ts">
import type { PeopleRead } from '@/client'

defineProps<{
  peoples: PeopleRead[]
  isLoading: boolean
}>()
</script>

<template>
  <div class="table-container">
    <h2>Список пользователей</h2>
    <div v-if="isLoading" class="loading-container">
      <div class="loading-spinner"></div>
    </div>
    <table v-else class="custom-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Фамилия</th>
          <th>Имя</th>
          <th>Пол</th>
          <th>Email</th>
          <th>Телефон</th>
          <th>Адрес</th>
          <th>Подробнее</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="people in peoples" :key="people.id">
          <td>{{ people.id }}</td>
          <td>{{ people.lastName }}</td>
          <td>{{ people.firstName || '—' }}</td>
          <td>
            <span :class="['gender-badge', people.gender.toLowerCase()]">
              {{ people.gender }}
            </span>
          </td>
          <td>
            <span v-if="people.email">{{ people.email }}</span>
            <span v-else>—</span>
          </td>
          <td class="text-nowrap">
            <span v-if="people.phone">{{ people.phone }}</span>
            <span v-else>—</span>
          </td>
          <td class="address-cell" :title="people.address">{{ people.address || '—' }}</td>
          <td>
            <RouterLink :to="`/${people.id}`" class="btn">Подробнее</RouterLink>
          </td>
        </tr>
        <tr v-if="peoples.length === 0">
          <td colspan="8" class="empty-row">Нет данных для отображения</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<style scoped>
.loading-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100%;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 3px solid #f3f3f3;
  border-radius: 50%;
  border-top-color: #3498db;
  animation: spin 1s ease-in-out infinite;
  -webkit-animation: spin 1s ease-in-out infinite;
}

@keyframes spin {
  to {
    -webkit-transform: rotate(360deg);
  }
}
@-webkit-keyframes spin {
  to {
    -webkit-transform: rotate(360deg);
  }
}
.table-container {
  width: 100%;
  overflow-x: auto;
  margin: 20px 0;
  font-family:
    system-ui,
    -apple-system,
    sans-serif;
}

h2 {
  color: #333;
  margin-bottom: 15px;
}

.custom-table {
  width: 100%;
  border-collapse: collapse;
  background-color: #ffffff;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  border-radius: 8px;
  overflow: hidden;
  text-align: left;
}

.custom-table th {
  background-color: #4f46e5;
  color: #ffffff;
  padding: 14px 16px;
  font-weight: 600;
  font-size: 14px;
}

.custom-table td {
  padding: 12px 16px;
  border-bottom: 1px solid #e5e7eb;
  color: #374151;
  font-size: 14px;
}

.custom-table tbody tr:last-child td {
  border-bottom: none;
}

.custom-table tbody tr:hover {
  background-color: #f9fafb;
}

.font-bold {
  font-weight: 600;
}

.text-nowrap {
  white-space: nowrap;
}

.address-cell {
  max-width: 250px;
  white-space: nowrap;
  overflow: hidden;
  text-transform: none;
  text-overflow: ellipsis;
}

a {
  color: #2563eb;
  text-decoration: none;
}

a:hover {
  text-decoration: underline;
}

.gender-badge {
  display: inline-block;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 500;
}

.gender-badge.male {
  background-color: #e0f2fe;
  color: #0369a1;
}

.gender-badge.female {
  background-color: #fce7f3;
  color: #be185d;
}

.empty-row {
  text-align: center;
  color: #9ca3af;
  padding: 30px;
}

.btn {
  padding: 0.4rem 0.75rem;
  background: #4f46e5;
  color: #fff;
  border-radius: 6px;
  font-size: 0.8rem;
  text-decoration: none;
  display: inline-block;
}

.btn:hover {
  background: #4338ca;
}
</style>
