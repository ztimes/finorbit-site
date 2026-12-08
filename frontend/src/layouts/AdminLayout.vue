<template>
  <div class="admin-shell">
    <aside class="admin-side">
      <div class="logo"><span class="brand-mark">F</span><span>FINORBIT 后台</span></div>
      <el-menu class="admin-menu" router :default-active="route.path" background-color="#0b1a37" text-color="#a9bcd8" active-text-color="#fff">
        <el-menu-item index="/admin">
          <el-icon><DataBoard /></el-icon><span>数据看板</span>
        </el-menu-item>
        <el-menu-item index="/admin/events">
          <el-icon><Calendar /></el-icon><span>峰会管理</span>
        </el-menu-item>
        <el-menu-item index="/admin/news">
          <el-icon><Document /></el-icon><span>新闻管理</span>
        </el-menu-item>
        <el-menu-item index="/admin/exhibitors">
          <el-icon><OfficeBuilding /></el-icon><span>展商管理</span>
        </el-menu-item>
        <el-menu-item index="/admin/registrations">
          <el-icon><Tickets /></el-icon><span>报名线索</span>
        </el-menu-item>
        <div style="height:20px" />
        <el-menu-item index="/">
          <el-icon><View /></el-icon><span>返回前台</span>
        </el-menu-item>
      </el-menu>
    </aside>
    <div class="admin-main">
      <div class="admin-top">
        <div style="font-weight:600;color:#1e293b">{{ route.meta.title || '后台管理' }}</div>
        <el-dropdown @command="onCommand">
          <span style="cursor:pointer;display:flex;align-items:center;gap:8px">
            <el-avatar :size="30" style="background:#2563eb">A</el-avatar>
            <span style="font-size:14px">管理员</span>
            <el-icon><ArrowDown /></el-icon>
          </span>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="front">查看前台</el-dropdown-item>
              <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
      <div class="admin-content"><router-view /></div>
    </div>
  </div>
</template>

<script setup>
import { useRoute, useRouter } from 'vue-router'
import { adminApi } from '@/api'
const route = useRoute()
const router = useRouter()
function onCommand(cmd) {
  if (cmd === 'front') router.push('/')
  if (cmd === 'logout') {
    // 通知后端撤销 token，再清除本地副本
    adminApi.logout().catch(() => {}).finally(() => {
      localStorage.removeItem('finorbit_admin_token')
      router.push('/admin/login')
    })
  }
}
</script>
