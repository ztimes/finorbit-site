<template>
  <div v-if="loading" class="container section"><el-skeleton :rows="8" animated /></div>
  <div v-else-if="error" class="container section">
    <el-empty :description="error">
      <el-button type="primary" @click="$router.push('/events')">返回峰会列表</el-button>
    </el-empty>
  </div>
  <div v-else-if="event">
    <section class="detail-hero" :class="`theme-${event.theme}`">
      <div class="container">
        <div class="crumb">首页 / 全球峰会 / {{ event.city }}</div>
        <div class="section-kicker" style="color:#c5e4ff">{{ event.type }} · {{ event.status }}</div>
        <h1>{{ event.title }}</h1>
        <p class="lead">{{ event.en_title }}</p>
        <div class="detail-meta">
          <div><span>日期</span><strong>{{ event.date }}</strong></div>
          <div><span>地点</span><strong>{{ event.country }} · {{ event.city }}</strong></div>
          <div><span>类型</span><strong>{{ event.type }}</strong></div>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="container detail-content">
        <div class="panel">
          <div class="section-kicker">About The Event</div>
          <h2 class="section-title" style="font-size:24px">活动介绍</h2>
          <div class="prose">{{ event.description }}</div>
          <div style="margin-top:30px;border-top:1px solid var(--line);padding-top:24px">
            <h3 style="color:var(--navy);font-size:17px">活动亮点</h3>
            <ul style="color:#475569;line-height:2.1;font-size:14px">
              <li>支付、数字资产与智能风控领域的前沿展示</li>
              <li>行业领袖与投资机构的主题演讲及圆桌对话</li>
              <li>一对一商务对接，拓展全球合作伙伴网络</li>
              <li>参展企业介绍、新产品发布与品牌曝光机会</li>
            </ul>
          </div>
        </div>
        <aside class="side-card">
          <h3>{{ event.status === '报名中' ? '报名参会' : '获取活动资讯' }}</h3>
          <p style="color:var(--muted);font-size:13px;line-height:1.8;margin-top:-6px">
            提交信息后，我们的工作人员将与您联系确认参会事宜。
          </p>
          <el-form :model="form" label-position="top" @submit.prevent="submit">
            <el-form-item label="姓名"><el-input v-model="form.name" placeholder="请输入姓名" /></el-form-item>
            <el-form-item label="公司名称"><el-input v-model="form.company" placeholder="请输入公司名称" /></el-form-item>
            <el-form-item label="邮箱"><el-input v-model="form.email" placeholder="name@company.com" /></el-form-item>
            <el-form-item label="手机"><el-input v-model="form.phone" placeholder="请输入手机号" /></el-form-item>
            <el-form-item label="身份">
              <el-select v-model="form.role" placeholder="请选择" style="width:100%">
                <el-option label="展商" value="展商" />
                <el-option label="观众" value="观众" />
                <el-option label="媒体" value="媒体" />
                <el-option label="合作伙伴" value="合作伙伴" />
              </el-select>
            </el-form-item>
            <el-button type="primary" style="width:100%" :loading="submitting" @click="submit">提交报名</el-button>
          </el-form>
          <el-alert v-if="success" title="报名提交成功，我们会尽快与您联系！" type="success" :closable="false" show-icon style="margin-top:14px" />
        </aside>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { publicApi } from '@/api'

const route = useRoute()
const event = ref(null)
const loading = ref(true)
const error = ref('')
const submitting = ref(false)
const success = ref(false)
const form = ref({ name: '', company: '', email: '', phone: '', role: '' })
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

async function submit() {
  const f = form.value
  if (!f.name.trim() || !f.email.trim()) {
    ElMessage.warning('请填写姓名和邮箱')
    return
  }
  if (!EMAIL_RE.test(f.email.trim())) {
    ElMessage.warning('请填写有效的邮箱地址')
    return
  }
  submitting.value = true
  try {
    await publicApi.register({ ...f, event_id: event.value.id })
    success.value = true
    form.value = { name: '', company: '', email: '', phone: '', role: '' }
  } catch (e) {
    // 拦截器已弹出具体错误，这里保持表单数据不丢失
    console.error('报名提交失败', e)
  } finally {
    submitting.value = false
  }
}

watch(() => route.params.id, async (id) => {
  loading.value = true
  error.value = ''
  event.value = null
  success.value = false
  if (!id || !/^\d+$/.test(String(id))) {
    error.value = '无效的活动地址'
    loading.value = false
    return
  }
  try {
    event.value = await publicApi.event(id)
  } catch (e) {
    error.value = e?.response?.status === 404 ? '活动不存在' : '活动加载失败，请稍后重试'
  } finally {
    loading.value = false
  }
}, { immediate: true })
</script>
