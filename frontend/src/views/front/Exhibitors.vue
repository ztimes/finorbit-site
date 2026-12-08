<template>
  <div>
    <section class="detail-hero theme-azure" style="padding:52px 0">
      <div class="container">
        <div class="crumb">首页 / 参展企业</div>
        <div class="section-kicker" style="color:#a5e9f5">Exhibitors</div>
        <h1 style="font-size:34px">参展企业</h1>
        <p class="lead">了解每一家（虚构的）参展企业，探索他们如何以清晰的方案连接全球市场。</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="panel" style="margin-bottom:24px;display:flex;gap:12px;align-items:center">
          <el-input v-model="keyword" placeholder="搜索展商名称或行业" clearable style="max-width:340px" @keyup.enter="load" @clear="load">
            <template #prefix><el-icon><Search /></el-icon></template>
          </el-input>
          <el-button type="primary" @click="load">搜索</el-button>
          <span style="color:#94a3b8;font-size:13px;margin-left:auto">共 {{ list.length }} 家展商</span>
        </div>
        <div v-loading="loading" class="exhibitor-grid">
          <article v-for="item in list" :key="item.id" class="exhibitor-card" @click="current = item">
            <div class="logo-tile" :class="`theme-${item.theme}`">{{ (item.name || '?').charAt(0) }}</div>
            <h3>{{ item.name }}</h3>
            <div class="industry">{{ item.industry }} · {{ item.country }}</div>
            <p>{{ item.description }}</p>
          </article>
        </div>
        <el-empty v-if="!loading && !list.length" description="没有找到相关展商" />
      </div>
    </section>
    <el-dialog v-model="dialogVisible" :title="current?.name" width="560px">
      <div v-if="current">
        <div class="logo-tile" :class="`theme-${current.theme}`" style="margin-bottom:16px">{{ (current.name || '?').charAt(0) }}</div>
        <div style="display:flex;gap:20px;color:var(--muted);font-size:13px;margin-bottom:16px">
          <span>行业：{{ current.industry }}</span><span>地区：{{ current.country }}</span>
        </div>
        <div style="font-size:13px;color:var(--muted);margin-bottom:8px">参与展会</div>
        <div style="font-weight:600;margin-bottom:18px">{{ current.event }}</div>
        <p style="line-height:2;color:#334155;font-size:14px">{{ current.description }}</p>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { publicApi } from '@/api'

const list = ref([])
const keyword = ref('')
const current = ref(null)
const loading = ref(false)
let requestSeq = 0
const dialogVisible = computed({
  get: () => !!current.value,
  set: (v) => { if (!v) current.value = null }
})

async function load() {
  const seq = ++requestSeq
  loading.value = true
  try {
    const data = await publicApi.exhibitors({ keyword: keyword.value || undefined })
    if (seq === requestSeq) list.value = data
  } catch {
    if (seq === requestSeq) list.value = []
  } finally {
    if (seq === requestSeq) loading.value = false
  }
}
onMounted(load)
</script>
