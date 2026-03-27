import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'home',
      component: () => import('../views/Home.vue')
    },
      {
      path: '/pets',
      name: 'pets',
      component: () => import('../views/PetListView.vue')
    },
  ]
})

export default router
