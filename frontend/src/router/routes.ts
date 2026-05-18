export default [
  {
    path: '/',
    name: 'peoples',
    component: () => import('@/pages/peoples.vue'),
  },
  {
    path: '/random',
    name: 'random',
    component: () => import('@/pages/people.vue'),
  },
  {
    path: '/:people_id',
    name: 'people',
    component: () => import('@/pages/people.vue'),
  },
]
