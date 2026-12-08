<template>
  <div>
    <section class="detail-hero theme-violet" style="padding:52px 0">
      <div class="container">
        <div class="crumb">首页 / 资讯中心</div>
        <div class="section-kicker" style="color:#ddd0ff">Insights &amp; Stories</div>
        <h1 style="font-size:34px">资讯中心</h1>
        <p class="lead">行业动态、高端访谈与展会公告，一站式掌握 FINORBIT 全球生态。以下资讯均为虚构演示内容。</p>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div style="display:flex;gap:10px;margin-bottom:26px;flex-wrap:wrap">
          <el-button v-for="c in categories" :key="c" round :type="active === c ? 'primary' : 'default'" @click="active = c">{{ c }}</el-button>
        </div>
        <div v-loading="loading" class="news-grid">
          <article v-for="item in filtered" :key="item.id" class="news-card" @click="$router.push(`/news/${item.id}`)">
            <div class="meta"><span class="tag">{{ item.category }}</span><span>{{ item.date }}</span><span style="margin-left:auto">{{ item.views ?? 0 }} 阅读</span></div>
            <h3>{{ item.title }}</h3>
            <p>{{ item.summary }}</p>
            <div class="read">阅读全文 →</div>
          </article>
        </div>
        <el-empty v-if="!loading && !filtered.length" description="暂无相关新闻" />
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { publicApi } from '@/api'

const list = ref([])
const active = ref('全部')
const loading = ref(true)
const categories = ['全部', '展商新闻', '高端访谈', '展会公告', '行业观察']
const filtered = computed(() => active.value === '全部' ? list.value : list.value.filter(n => n.category === active.value))
onMounted(async () => {
  try {
    list.value = await publicApi.news({ limit: 50 })
  } catch {
    list.value = []
  } finally {
    loading.value = false
  }
})
</script>
