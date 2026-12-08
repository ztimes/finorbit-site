<template>
  <div>
    <section class="detail-hero theme-midnight" style="padding:52px 0">
      <div class="container">
        <div class="crumb">首页 / 全球峰会</div>
        <div class="section-kicker" style="color:#6dd3ff">Global Summits</div>
        <h1 style="font-size:34px">全球峰会</h1>
        <p class="lead">覆盖全球 18 个国家与城市，120+ 场峰会与沙龙，连接行业智慧与商业机会。以下均为虚构演示活动。</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="panel" style="margin-bottom:24px;display:flex;gap:14px;flex-wrap:wrap;align-items:center">
          <el-input v-model="keyword" placeholder="搜索城市、国家或活动名称" clearable style="width:280px"
                    @keyup.enter="load" @clear="load">
            <template #prefix><el-icon><Search /></el-icon></template>
          </el-input>
          <el-select v-model="status" placeholder="全部状态" clearable style="width:150px" @change="load">
            <el-option label="报名中" value="报名中" />
            <el-option label="期待中" value="期待中" />
            <el-option label="精彩回顾" value="精彩回顾" />
          </el-select>
          <el-select v-model="type" placeholder="全部类型" clearable style="width:140px" @change="load">
            <el-option label="峰会" value="峰会" />
            <el-option label="沙龙" value="沙龙" />
          </el-select>
          <el-button type="primary" @click="load">筛选</el-button>
          <span style="color:#94a3b8;font-size:13px;margin-left:auto">共 {{ events.length }} 场活动</span>
        </div>
        <div v-loading="loading" class="event-grid">
          <article v-for="item in events" :key="item.id" class="event-card" @click="$router.push(`/events/${item.id}`)">
            <div class="cover" :class="`theme-${item.theme}`">
              <span class="badge" :class="item.status === '报名中' ? 'signup' : (item.status === '精彩回顾' ? 'review' : '')">{{ item.status }}</span>
              <span class="cover-label">{{ item.type }} · {{ item.country }}</span>
            </div>
            <div class="event-body">
              <div><span class="event-date">{{ item.date }}</span><span class="event-place">{{ item.city }}</span></div>
              <h3>{{ item.title }}</h3>
              <p>{{ item.summary }}</p>
              <div class="event-foot"><span>{{ item.status === '报名中' ? '立即报名' : '查看详情' }}</span><el-icon><ArrowRight /></el-icon></div>
            </div>
          </article>
        </div>
        <el-empty v-if="!loading && !events.length" description="没有找到符合条件的活动" />
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { publicApi } from '@/api'

const events = ref([])
const keyword = ref('')
const status = ref('')
const type = ref('')
const loading = ref(false)
let requestSeq = 0

async function load() {
  const seq = ++requestSeq
  loading.value = true
  try {
    const data = await publicApi.events({ keyword: keyword.value || undefined, status: status.value || undefined, type: type.value || undefined })
    if (seq === requestSeq) events.value = data
  } catch (e) {
    if (seq === requestSeq) events.value = []
    // 拦截器已提示错误
  } finally {
    if (seq === requestSeq) loading.value = false
  }
}
onMounted(load)
</script>
