<template>
  <div>
    <div class="admin-page-head">
      <div><h2>{{ title }}</h2><p>{{ description }}</p></div>
      <el-button v-if="!readonly" type="primary" @click="openCreate"><el-icon><Plus /></el-icon> 新增</el-button>
    </div>
    <div class="panel">
      <div style="display:flex;gap:12px;margin-bottom:16px">
        <el-input v-model="search" :placeholder="searchPlaceholder || '搜索关键字'" clearable style="width:280px">
          <template #prefix><el-icon><Search /></el-icon></template>
        </el-input>
        <span style="color:#94a3b8;font-size:13px;margin-left:auto;align-self:center">共 {{ filtered.length }} 条记录</span>
      </div>
      <el-table :data="filtered" v-loading="loading" border stripe style="width:100%" max-height="620">
        <el-table-column v-for="col in columns" :key="col.prop" :prop="col.prop" :label="col.label" :width="col.width"
                         show-overflow-tooltip />
        <el-table-column label="操作" :width="readonly ? 90 : 160" fixed="right" align="center">
          <template #default="{ row }">
            <el-button v-if="!readonly" link type="primary" size="small" @click="openEdit(row)">编辑</el-button>
            <el-button link type="danger" size="small" @click="remove(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <el-empty v-if="!loading && !filtered.length" description="暂无数据" :image-size="80" />
    </div>

    <el-dialog v-model="dialogVisible" :title="editingId ? `编辑${title}` : `新增${title}`" width="640px" destroy-on-close>
      <el-form :model="form" label-position="top">
        <el-row :gutter="16">
          <el-col v-for="field in fields" :key="field.key" :span="field.span || 12">
            <el-form-item :label="field.label" :required="field.required">
              <el-input v-if="field.type === 'textarea' || !field.type" v-model="form[field.key]"
                        :type="field.type === 'textarea' ? 'textarea' : 'text'" :rows="field.type === 'textarea' ? 3 : 1"
                        :placeholder="field.placeholder || ''" />
              <el-select v-else-if="field.type === 'select'" v-model="form[field.key]" :placeholder="field.placeholder || '请选择'" style="width:100%">
                <el-option v-for="opt in field.options" :key="opt" :label="opt" :value="opt" />
              </el-select>
              <el-input-number v-else-if="field.type === 'number'" v-model="form[field.key]" :min="0" style="width:100%" />
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="saving" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/api'

const props = defineProps({
  resource: { type: String, required: true },
  title: { type: String, required: true },
  description: { type: String, default: '' },
  columns: { type: Array, required: true },
  fields: { type: Array, default: () => [] },
  searchPlaceholder: { type: String, default: '搜索关键字' },
  readonly: { type: Boolean, default: false }
})

const list = ref([])
const loading = ref(false)
const saving = ref(false)
const search = ref('')
const dialogVisible = ref(false)
const editingId = ref(null)
const form = ref({})

const filtered = computed(() => {
  if (!search.value) return list.value
  const q = search.value.toLowerCase()
  return list.value.filter(row => Object.values(row).some(v => String(v ?? '').toLowerCase().includes(q)))
})

async function load() {
  loading.value = true
  try {
    list.value = await adminApi.list(props.resource)
  } catch {
    // 拦截器已提示错误，保留原列表
  } finally {
    loading.value = false
  }
}

function emptyForm() {
  const obj = {}
  props.fields.forEach(f => { obj[f.key] = f.type === 'number' ? 0 : '' })
  return obj
}

function openCreate() {
  editingId.value = null
  form.value = emptyForm()
  dialogVisible.value = true
}

function openEdit(row) {
  editingId.value = row.id
  form.value = { ...row }
  dialogVisible.value = true
}

async function save() {
  const missing = props.fields.find(f => f.required && !String(form.value[f.key] ?? '').trim())
  if (missing) {
    ElMessage.warning(`请填写${missing.label}`)
    return
  }
  saving.value = true
  try {
    const payload = { ...form.value }
    delete payload.id
    delete payload.created_at
    delete payload.views
    if (editingId.value) await adminApi.update(props.resource, editingId.value, payload)
    else await adminApi.create(props.resource, payload)
    ElMessage.success('保存成功')
    dialogVisible.value = false
    await load()
  } finally {
    saving.value = false
  }
}

async function remove(row) {
  try {
    await ElMessageBox.confirm(`确认删除「${row.title || row.name || row.event_title || '#' + row.id}」？此操作不可撤销。`, '提示', { type: 'warning' })
    await adminApi.remove(props.resource, row.id)
    ElMessage.success('删除成功')
    await load()
  } catch (e) {
    // 取消删除属正常操作；其他错误由拦截器提示
    if (e !== 'cancel' && e?.toString?.() !== 'cancel') console.error('删除失败', e)
  }
}

onMounted(load)
</script>
