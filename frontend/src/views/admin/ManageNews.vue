<template>
  <ResourceManager resource="news" title="新闻" description="发布展商新闻、高端访谈与展会公告"
    :columns="columns" :fields="fields" search-placeholder="搜索新闻标题或分类" />
</template>

<script setup>
import ResourceManager from '@/components/ResourceManager.vue'
const columns = [
  { prop: 'id', label: 'ID', width: 70 },
  { prop: 'title', label: '标题', width: 320 },
  { prop: 'category', label: '分类', width: 110 },
  { prop: 'date', label: '发布日期', width: 120 },
  { prop: 'views', label: '阅读数', width: 90 }
]
const themes = ['ocean', 'aurora', 'violet', 'midnight', 'desert', 'sunset', 'azure']
const fields = [
  { key: 'title', label: '新闻标题', required: true, span: 24 },
  { key: 'summary', label: '摘要', type: 'textarea', span: 24 },
  { key: 'content', label: '正文', type: 'textarea', span: 24 },
  { key: 'category', label: '分类', type: 'select', options: ['展商新闻', '高端访谈', '展会公告', '行业观察'] },
  { key: 'date', label: '发布日期（YYYY-MM-DD）', required: true },
  { key: 'theme', label: '封面风格', type: 'select', options: themes }
]
</script>
