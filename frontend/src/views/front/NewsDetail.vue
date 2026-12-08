<template>
  <div v-if="loading" class="container section"><el-skeleton :rows="8" animated /></div>
  <div v-else-if="error" class="container section">
    <el-empty :description="error">
      <el-button type="primary" @click="$router.push('/news')">返回新闻列表</el-button>
    </el-empty>
  </div>
  <div v-else-if="article">
    <section class="detail-hero" :class="`theme-${article.theme}`" style="padding:52px 0">
      <div class="container">
        <div class="crumb">首页 / 展商新闻 / 正文</div>
        <div class="section-kicker" style="color:#c9e5ff">{{ article.category }}</div>
        <h1 style="font-size:32px;max-width:900px">{{ article.title }}</h1>
        <p class="lead">{{ article.date }} · {{ article.views ?? 0 }} 阅读</p>
      </div>
    </section>
    <section class="section">
      <div class="container detail-content">
        <div class="panel">
          <div class="prose">{{ article.content }}</div>
          <div style="margin-top:32px;padding-top:20px;border-top:1px solid var(--line)">
            <el-button @click="$router.push('/news')">返回新闻列表</el-button>
          </div>
        </div>
        <aside class="side-card">
          <h3>更多资讯</h3>
          <div v-for="item in others" :key="item.id" @click="$router.push(`/news/${item.id}`)"
               style="cursor:pointer;padding:12px 0;border-bottom:1px solid var(--line)">
            <div style="font-size:13px;color:var(--muted)">{{ item.date }} · {{ item.category }}</div>
            <div style="font-size:14px;font-weight:600;color:var(--navy);line-height:1.6;margin-top:4px">{{ item.title }}</div>
          </div>
        </aside>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { publicApi } from '@/api'

const route = useRoute()
const article = ref(null)
const others = ref([])
const loading = ref(true)
const error = ref('')
// 模块内缓存：同一会话里只请求一次列表，避免每次进详情都拉全量新闻
let newsCache = null

async function fetchDetail(id) {
  loading.value = true
  error.value = ''
  article.value = null
  others.value = []
  if (!id || !/^\d+$/.test(String(id))) {
    error.value = '无效的资讯地址'
    loading.value = false
    return
  }
  try {
    const detail = await publicApi.article(id)
    article.value = detail
    try {
      if (!newsCache) newsCache = await publicApi.news({ limit: 50 })
      others.value = newsCache.filter(n => n.id !== detail.id).slice(0, 4)
    } catch {
      // 侧栏推荐失败不影响正文展示
      others.value = []
    }
  } catch (e) {
    error.value = e?.response?.status === 404 ? '资讯不存在' : '资讯加载失败，请稍后重试'
  } finally {
    loading.value = false
  }
}

watch(() => route.params.id, fetchDetail, { immediate: true })
</script>
