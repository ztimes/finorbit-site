<template>
  <ResourceManager resource="exhibitors" title="展商" description="维护参展企业名录与实勘介绍"
    :columns="columns" :fields="fields" search-placeholder="搜索展商名称、行业或地区" />
</template>

<script setup>
import ResourceManager from '@/components/ResourceManager.vue'
const columns = [
  { prop: 'id', label: 'ID', width: 70 },
  { prop: 'name', label: '展商名称', width: 200 },
  { prop: 'en_name', label: '英文/别名', width: 160 },
  { prop: 'country', label: '地区', width: 110 },
  { prop: 'industry', label: '行业', width: 140 },
  { prop: 'event', label: '参与展会', width: 240 }
]
const themes = ['ocean', 'aurora', 'violet', 'midnight', 'desert', 'sunset', 'azure']
const fields = [
  { key: 'name', label: '展商名称', required: true },
  { key: 'en_name', label: '英文名称/别名' },
  { key: 'country', label: '国家/地区' },
  { key: 'industry', label: '行业' },
  { key: 'event', label: '参与展会' },
  { key: 'theme', label: '标识配色', type: 'select', options: themes },
  { key: 'description', label: '企业介绍', type: 'textarea', span: 24 }
]
</script>
