<template>
  <ResourceManager resource="registrations" title="报名线索" description="查看并管理从前台提交的报名信息" readonly
    :columns="columns" search-placeholder="搜索姓名、公司、邮箱或展会" />
</template>

<script setup>
import ResourceManager from '@/components/ResourceManager.vue'
const columns = [
  { prop: 'id', label: 'ID', width: 70 },
  { prop: 'name', label: '姓名', width: 110 },
  { prop: 'company', label: '公司', width: 180 },
  { prop: 'email', label: '邮箱', width: 220 },
  { prop: 'phone', label: '手机', width: 140 },
  { prop: 'role', label: '身份', width: 100 },
  { prop: 'event_title', label: '意向展会', width: 260 },
  { prop: 'created_at', label: '提交时间', width: 175 }
]
</script>
