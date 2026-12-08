<template>
  <div>
    <section class="detail-hero theme-ocean" style="padding:52px 0">
      <div class="container">
        <div class="crumb">首页 / 报名参会</div>
        <div class="section-kicker" style="color:#b9e6ff">Registration</div>
        <h1 style="font-size:34px">报名参会</h1>
        <p class="lead">选择您感兴趣的活动，填写信息，我们将在 1–2 个工作日内与您确认。</p>
      </div>
    </section>
    <section class="section">
      <div class="container detail-content" style="grid-template-columns:1fr 380px">
        <div class="panel">
          <el-result v-if="success" icon="success" title="报名提交成功" sub-title="感谢您的关注，我们会尽快与您联系确认参会事宜。">
            <template #extra>
              <el-button type="primary" @click="success = false">再提交一份</el-button>
              <el-button @click="$router.push('/events')">浏览其他活动</el-button>
            </template>
          </el-result>
          <template v-else>
            <div class="section-kicker">Registration Form</div>
            <h2 class="section-title" style="font-size:24px">填写报名信息</h2>
            <el-form :model="form" label-position="top" style="max-width:680px">
              <el-form-item label="意向活动">
                <el-select v-model="form.event_id" placeholder="请选择活动（可留空）" clearable style="width:100%">
                  <el-option v-for="e in events" :key="e.id" :label="`${e.date} · ${e.title}`" :value="e.id" />
                </el-select>
              </el-form-item>
              <el-row :gutter="16">
                <el-col :span="12"><el-form-item label="姓名 *"><el-input v-model="form.name" placeholder="请输入姓名" /></el-form-item></el-col>
                <el-col :span="12"><el-form-item label="公司名称"><el-input v-model="form.company" placeholder="请输入公司名称" /></el-form-item></el-col>
              </el-row>
              <el-row :gutter="16">
                <el-col :span="12"><el-form-item label="邮箱 *"><el-input v-model="form.email" placeholder="name@company.com" /></el-form-item></el-col>
                <el-col :span="12"><el-form-item label="手机"><el-input v-model="form.phone" placeholder="请输入手机号" /></el-form-item></el-col>
              </el-row>
              <el-form-item label="身份">
                <el-select v-model="form.role" placeholder="请选择" clearable style="width:100%">
                  <el-option label="展商" value="展商" /><el-option label="观众" value="观众" />
                  <el-option label="媒体" value="媒体" /><el-option label="合作伙伴" value="合作伙伴" />
                </el-select>
              </el-form-item>
              <el-form-item label="留言"><el-input v-model="form.message" type="textarea" :rows="4" placeholder="希望了解的内容或合作需求" /></el-form-item>
              <el-button type="primary" size="large" :loading="submitting" @click="submit">提交报名</el-button>
            </el-form>
          </template>
        </div>
        <aside class="side-card">
          <h3>报名须知</h3>
          <ul style="padding-left:18px;color:#475569;line-height:2;font-size:13px">
            <li>请填写真实有效的联系方式，便于我们确认参会信息。</li>
            <li>报名成功后，工作人员将通过邮件或电话与您联系。</li>
            <li>活动日程与场地信息以最终确认通知为准。</li>
            <li>如需咨询商务合作，可在留言中说明需求。</li>
          </ul>
          <div style="margin-top:18px;padding:14px;background:#f1f6ff;border-radius:8px;color:#475569;font-size:12px;line-height:1.8">
            <strong style="color:var(--navy)">温馨提示：</strong>本页面为演示站点，报名数据将保存在本地 SQLite 数据库，可在后台「报名线索」中查看。
          </div>
        </aside>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { publicApi } from '@/api'

const events = ref([])
const success = ref(false)
const submitting = ref(false)
const form = ref({ event_id: null, name: '', company: '', email: '', phone: '', role: '', message: '' })

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
const PHONE_RE = /^[\d+\-\s]{6,20}$/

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
  if (f.phone && !PHONE_RE.test(f.phone.trim())) {
    ElMessage.warning('请填写有效的联系电话')
    return
  }
  submitting.value = true
  try {
    await publicApi.register(f)
    success.value = true
    form.value = { event_id: null, name: '', company: '', email: '', phone: '', role: '', message: '' }
  } catch {
    // 拦截器已提示错误，保留表单数据便于修改
  } finally {
    submitting.value = false
  }
}
onMounted(async () => {
  try {
    events.value = await publicApi.events()
  } catch {
    events.value = []
  }
})
</script>
