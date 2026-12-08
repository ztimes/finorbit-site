<template>
  <div>
    <section class="hero">
      <div class="container hero-inner">
        <div>
          <span class="hero-eyebrow"><span class="dot" /> FINORBIT GLOBAL FINTECH SUMMIT SERIES</span>
          <h1>连接全球金融科技的<br /><span class="accent">下一轨道</span></h1>
          <p class="hero-lead">
            FINORBIT（星轨金融科技展）是一个自创的演示品牌，聚焦支付创新、数字资产与智能风控。
            我们把创业者、投资机构与技术团队带到同一场对话中，探索金融科技的更多可能。本站所有活动与数据均为虚构。
          </p>
          <div class="hero-buttons">
            <button class="hero-btn primary" @click="$router.push('/register')">立即报名 <el-icon><ArrowRight /></el-icon></button>
            <button class="hero-btn ghost" @click="$router.push('/events')">查看全球峰会</button>
          </div>
        </div>
        <div class="hero-ticket">
          <div class="ticket-label">NEXT STOP · 2027</div>
          <div class="ticket-title">FINORBIT<br />SHANGHAI 2027</div>
          <div class="ticket-meta">
            <div><span>DATE</span><strong>2027.03.18</strong></div>
            <div><span>TIME</span><strong>09:00 - 18:00</strong></div>
            <div><span>VENUE</span><strong>上海</strong></div>
          </div>
          <div class="ticket-bottom">
            <span>支付 · 数字资产 · 智能风控 · 开放银行</span>
            <el-icon><Right /></el-icon>
          </div>
        </div>
      </div>
    </section>

    <div class="stats-wrap">
      <div class="container stats-grid">
        <div class="stat-item"><div class="num">18<em>/42</em></div><div class="label">覆盖国家 / 城市</div></div>
        <div class="stat-item"><div class="num">138000<em>+</em></div><div class="label">总与会者</div></div>
        <div class="stat-item"><div class="num">120<em>+</em></div><div class="label">举办场次</div></div>
        <div class="stat-item"><div class="num">2600<em>+</em></div><div class="label">参展企业</div></div>
      </div>
    </div>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <div class="section-kicker">Global Summits</div>
          <h2 class="section-title">全球峰会</h2>
          <p class="section-sub">从上海到伦敦，从峰会到沙龙，FINORBIT 在不同市场连接金融科技的现在与未来。</p>
        </div>
        <div style="display:flex;gap:10px;margin-bottom:24px;flex-wrap:wrap">
          <el-button v-for="tab in tabs" :key="tab.value" :type="activeTab === tab.value ? 'primary' : 'default'"
                     round @click="activeTab = tab.value">{{ tab.label }}</el-button>
        </div>
        <div class="event-grid">
          <article v-for="item in displayedEvents" :key="item.id" class="event-card" @click="$router.push(`/events/${item.id}`)">
            <div class="cover" :class="`theme-${item.theme}`">
              <span class="badge" :class="badgeClass(item.status)">{{ item.status }}</span>
              <span class="cover-label">{{ item.type }} · {{ item.country }}</span>
            </div>
            <div class="event-body">
              <div><span class="event-date">{{ item.date }}</span><span class="event-place">{{ item.city }}</span></div>
              <h3>{{ item.title }}</h3>
              <p>{{ item.summary }}</p>
              <div class="event-foot">
                <span>{{ item.status === '报名中' ? '立即报名' : '查看详情' }}</span>
                <el-icon><ArrowRight /></el-icon>
              </div>
            </div>
          </article>
        </div>
        <div style="text-align:center;margin-top:32px">
          <el-button round @click="$router.push('/events')">查看全部活动 <el-icon class="el-icon--right"><ArrowRight /></el-icon></el-button>
        </div>
      </div>
    </section>

    <section class="section bg">
      <div class="container">
        <div class="section-head">
          <div class="section-kicker">Insights</div>
          <h2 class="section-title">资讯中心</h2>
          <p class="section-sub">来自虚构展商与行业人物的一线观点与最新动态，全部为演示内容。</p>
        </div>
        <div class="news-grid">
          <article v-for="item in news" :key="item.id" class="news-card" @click="$router.push(`/news/${item.id}`)">
            <div class="meta"><span class="tag">{{ item.category }}</span><span>{{ item.date }}</span></div>
            <h3>{{ item.title }}</h3>
            <p>{{ item.summary }}</p>
            <div class="read">阅读全文 →</div>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <div class="section-kicker">Exhibitors</div>
          <h2 class="section-title">参展企业</h2>
          <p class="section-sub">与虚构的行业伙伴一起，探索更清晰、更可信的金融科技连接。</p>
        </div>
        <div class="exhibitor-grid">
          <article v-for="item in exhibitors" :key="item.id" class="exhibitor-card" @click="$router.push('/exhibitors')">
            <div class="logo-tile" :class="`theme-${item.theme}`">{{ item.name.charAt(0) }}</div>
            <h3>{{ item.name }}</h3>
            <div class="industry">{{ item.industry }} · {{ item.country }}</div>
            <p>{{ item.description }}</p>
          </article>
        </div>
      </div>
    </section>

    <section class="cta-band">
      <div class="container cta-inner">
        <div>
          <h2>与全球金融科技决策者面对面</h2>
          <p>报名参会或申请展位，开启您的全球市场连接之旅。本站数据均为虚构演示。</p>
        </div>
        <button class="hero-btn primary" @click="$router.push('/register')">立即报名参会 <el-icon><ArrowRight /></el-icon></button>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { publicApi } from '@/api'

const events = ref([])
const news = ref([])
const exhibitors = ref([])
const activeTab = ref('all')
const tabs = [
  { label: '全部活动', value: 'all' },
  { label: '报名中', value: 'signup' },
  { label: '期待中', value: 'upcoming' },
  { label: '精彩回顾', value: 'review' }
]

const displayedEvents = computed(() => {
  const sorted = [...events.value].sort((a, b) => (a.date || '').localeCompare(b.date || ''))
  if (activeTab.value === 'signup') return sorted.filter(e => e.status === '报名中')
  if (activeTab.value === 'upcoming') return sorted.filter(e => e.status === '期待中')
  if (activeTab.value === 'review') return sorted.filter(e => e.status === '精彩回顾').reverse()
  return [...sorted.filter(e => e.status !== '精彩回顾'), ...sorted.filter(e => e.status === '精彩回顾')].slice(0, 9)
})

function badgeClass(status) {
  if (status === '报名中') return 'signup'
  if (status === '精彩回顾') return 'review'
  return ''
}

onMounted(async () => {
  // 单个接口失败不影响其他区块展示
  const [e, n, x] = await Promise.allSettled([
    publicApi.events(),
    publicApi.news({ limit: 3 }),
    publicApi.exhibitors()
  ])
  if (e.status === 'fulfilled') events.value = e.value
  if (n.status === 'fulfilled') news.value = n.value
  if (x.status === 'fulfilled') exhibitors.value = x.value
})
</script>
