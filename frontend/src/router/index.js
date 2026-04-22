import { createRouter, createWebHistory } from 'vue-router'

import Login from '../views/Login.vue'
import VideoList from '../views/VideoList.vue'
import Recommend from '../views/Recommend.vue'
import User from '../views/User.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: Login },
  { path: '/videos', component: VideoList },
  { path: '/recommend', component: Recommend },
  { path: '/user', component: User }
]

export default createRouter({
  history: createWebHistory(),
  routes
})