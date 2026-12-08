<template>
  <div class="login-page">
    <div class="login-card">
      <div class="brand" style="margin-bottom:28px">
        <span class="brand-mark">F</span>
        <span><span class="brand-fin">FIN</span><span class="brand-orbit">ORBIT</span></span>
      </div>
      <h2>后台管理登录</h2>
      <p class="tip">管理峰会、资讯、参展企业与报名线索</p>
      <el-form :model="form" label-position="top" @keyup.enter="submit">
        <el-form-item label="账号"><el-input v-model="form.username" placeholder="请输入账号" size="large" /></el-form-item>
        <el-form-item label="密码"><el-input v-model="form.password" type="password" show-password placeholder="请输入密码" size="large" /></el-form-item>
        <el-button type="primary" size="large" style="width:100%" :loading="loading" @click="submit">登录</el-button>
      </el-form>
      <div style="margin-top:18px;padding:12px;background:#f1f6ff;border-radius:8px;color:#64748b;font-size:12px;line-height:1.7">
        演示环境，账号密码见项目 README.md；线上部署请通过环境变量设置。<br />
        <router-link to="/" style="color:#2563eb">← 返回网站前台</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { adminApi } from '@/api'

const router = useRouter()
const loading = ref(false)
const form = ref({ username: '', password: '' })

async function submit() {
  if (!form.value.username.trim() || !form.value.password) {
    ElMessage.warning('请输入账号和密码')
    return
  }
  loading.value = true
  try {
    const res = await adminApi.login(form.value)
    localStorage.setItem('finorbit_admin_token', res.token)
    ElMessage.success('登录成功')
    router.push('/admin')
  } catch {
    // 拦截器已提示账号或密码错误，保留输入便于修改
  } finally {
    loading.value = false
  }
}
</script>
