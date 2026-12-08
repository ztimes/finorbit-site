<template>
  <ResourceManager resource="events" title="峰会" description="管理全球峰会、沙龙日程与报名状态"
    :columns="columns" :fields="fields" search-placeholder="搜索活动名称、城市或国家" />
</template>

<script setup>
import ResourceManager from '@/components/ResourceManager.vue'
const columns = [
  { prop: 'id', label: 'ID', width: 70 },
  { prop: 'title', label: '活动名称', width: 260 },
  { prop: 'country', label: '国家/地区', width: 120 },
  { prop: 'city', label: '城市', width: 100 },
  { prop: 'date', label: '日期', width: 180 },
  { prop: 'type', label: '类型', width: 80 },
  { prop: 'status', label: '状态', width: 100 }
]
const themes = ['ocean', 'aurora', 'violet', 'midnight', 'desert', 'sunset', 'azure']
const fields = [
  { key: 'title', label: '活动名称', required: true },
  { key: 'en_title', label: '英文名称' },
  { key: 'country', label: '国家/地区' },
  { key: 'city', label: '城市', required: true },
  { key: 'date', label: '日期（如 2027-03-16）', required: true },
  { key: 'type', label: '类型', type: 'select', options: ['峰会', '沙龙'] },
  { key: 'status', label: '状态', type: 'select', options: ['报名中', '期待中', '精彩回顾'] },
  { key: 'theme', label: '封面风格', type: 'select', options: themes },
  { key: 'summary', label: '简介', type: 'textarea', span: 24 },
  { key: 'description', label: '详细介绍', type: 'textarea', span: 24 }
]
</script>
