<template>
  <div>
    <div class="admin-page-head">
      <div><h2>数据看板</h2><p>欢迎回来，以下是站点内容与报名数据概览。</p></div>
      <el-button @click="$router.push('/')">查看前台网站</el-button>
    </div>
    <div class="stat-cards">
      <div class="stat-card"><div class="icon-box theme-ocean" style="color:#fff"><el-icon><Calendar /></el-icon></div><div class="value">{{ stats.counts?.events ?? '—' }}</div><div class="name">峰会 / 沙龙</div></div>
      <div class="stat-card"><div class="icon-box theme-violet" style="color:#fff"><el-icon><Document /></el-icon></div><div class="value">{{ stats.counts?.news ?? '—' }}</div><div class="name">新闻资讯</div></div>
      <div class="stat-card"><div class="icon-box theme-aurora" style="color:#fff"><el-icon><OfficeBuilding /></el-icon></div><div class="value">{{ stats.counts?.exhibitors ?? '—' }}</div><div class="name">展商记录</div></div>
      <div class="stat-card"><div class="icon-box theme-desert" style="color:#fff"><el-icon><Tickets /></el-icon></div><div class="value">{{ stats.counts?.registrations ?? '—' }}</div><div class="name">报名线索</div></div>
    </div>
    <div style="display:grid;grid-template-columns:1.4fr 1fr;gap:18px">
      <div class="panel">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px">
          <h3 style="margin:0;font-size:16px;color:var(--navy)">最新报名</h3>
          <el-button link type="primary" @click="$router.push('/admin/registrations')">查看全部 →</el-button>
        </div>
        <el-table :data="stats.recent_registrations || []" size="small" border>
          <el-table-column prop="name" label="姓名" width="100" />
          <el-table-column prop="company" label="公司" show-overflow-tooltip />
          <el-table-column prop="event_title" label="意向展会" show-overflow-tooltip />
          <el-table-column prop="created_at" label="提交时间" width="160" />
        </el-table>
        <el-empty v-if="!(stats.recent_registrations || []).length" description="暂无报名记录" :image-size="70" />
      </div>
      <div class="panel">
        <h3 style="margin:0 0 14px;font-size:16px;color:var(--navy)">快捷操作</h3>
        <div style="display:grid;gap:10px">
          <el-button @click="$router.push('/admin/events')"><el-icon><Calendar /></el-icon> 管理峰会与全球日程</el-button>
          <el-button @click="$router.push('/admin/news')"><el-icon><Document /></el-icon> 发布新闻与访谈</el-button>
          <el-button @click="$router.push('/admin/exhibitors')"><el-icon><OfficeBuilding /></el-icon> 维护展商名录</el-button>
          <el-button @click="$router.push('/admin/registrations')"><el-icon><Tickets /></el-icon> 查看报名线索</el-button>
        </div>
        <div style="margin-top:18px;padding:14px;background:#f8fafc;border-radius:8px;font-size:12px;color:var(--muted);line-height:1.9">
          覆盖 {{ stats.countries || 0 }} 个国家、{{ stats.cities || 0 }} 个城市。<br />
          累计与会者 {{ stats.attendees || 0 }}+，参展商 {{ stats.exhibitor_total || 0 }}+。
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { adminApi } from '@/api'

const stats = ref({})
onMounted(async () => {
  try {
    stats.value = await adminApi.stats()
  } catch {
    // 拦截器已处理 401 与错误提示
  }
})
</script>
