import { createRouter, createWebHistory } from 'vue-router'
import FrontLayout from '@/layouts/FrontLayout.vue'
import AdminLayout from '@/layouts/AdminLayout.vue'

const routes = [
  {
    path: '/',
    component: FrontLayout,
    children: [
      { path: '', name: 'home', component: () => import('@/views/front/Home.vue'), meta: { title: '首页' } },
      { path: 'events', name: 'events', component: () => import('@/views/front/Events.vue'), meta: { title: '全球峰会' } },
      { path: 'events/:id', name: 'event-detail', component: () => import('@/views/front/EventDetail.vue'), meta: { title: '活动详情' } },
      { path: 'news', name: 'news', component: () => import('@/views/front/News.vue'), meta: { title: '展商新闻' } },
      { path: 'news/:id', name: 'news-detail', component: () => import('@/views/front/NewsDetail.vue'), meta: { title: '新闻详情' } },
      { path: 'exhibitors', name: 'exhibitors', component: () => import('@/views/front/Exhibitors.vue'), meta: { title: '参展企业' } },
      { path: 'about', name: 'about', component: () => import('@/views/front/About.vue'), meta: { title: '关于我们' } },
      { path: 'register', name: 'register', component: () => import('@/views/front/Register.vue'), meta: { title: '报名参会' } }
    ]
  },
  {
    path: '/admin/login',
    name: 'admin-login',
    component: () => import('@/views/admin/Login.vue'),
    meta: { title: '后台登录' }
  },
  {
    path: '/admin',
    component: AdminLayout,
    meta: { requiresAuth: true },
    children: [
      { path: '', name: 'admin-dashboard', component: () => import('@/views/admin/Dashboard.vue'), meta: { title: '数据看板' } },
      { path: 'events', name: 'admin-events', component: () => import('@/views/admin/ManageEvents.vue'), meta: { title: '峰会管理' } },
      { path: 'news', name: 'admin-news', component: () => import('@/views/admin/ManageNews.vue'), meta: { title: '新闻管理' } },
      { path: 'exhibitors', name: 'admin-exhibitors', component: () => import('@/views/admin/ManageExhibitors.vue'), meta: { title: '展商管理' } },
      { path: 'registrations', name: 'admin-registrations', component: () => import('@/views/admin/ManageRegistrations.vue'), meta: { title: '报名线索' } }
    ]
  },
  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    return savedPosition || { top: 0 }
  }
})

router.beforeEach(async (to, from, next) => {
  document.title = to.meta.title ? `${to.meta.title} · FINORBIT` : 'FINORBIT · 星轨金融科技展'
  const token = localStorage.getItem('finorbit_admin_token')
  if ((to.meta.requiresAuth || to.name === 'admin-login') && token) {
    // 服务端校验 token 有效性（过期/退出后不再放行）
    const { adminApi } = await import('@/api')
    let valid = false
    try {
      await adminApi.me()
      valid = true
    } catch {
      localStorage.removeItem('finorbit_admin_token')
    }
    if (to.name === 'admin-login') {
      next(valid ? { name: 'admin-dashboard' } : undefined)
      return
    }
    next(valid ? undefined : { name: 'admin-login' })
    return
  }
  if (to.meta.requiresAuth) {
    next({ name: 'admin-login' })
    return
  }
  next()
})

export default router
