<template>
  <div class="example-table-container">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h3 class="mb-0">예제 데이터 테이블</h3>
      <button class="btn btn-primary" @click="refreshData">
        <span class="spinner-border spinner-border-sm me-2" v-if="loading" role="status"></span>
        새로고침
      </button>
    </div>
    
    <BootstrapTable
      :items="tableData"
      :columns="columns"
      :loading="loading"
      :show-actions="true"
      :show-pagination="true"
      :current-page="currentPage"
      :page-size="pageSize"
      :total-items="totalItems"
      @edit="handleEdit"
      @delete="handleDelete"
      @page-change="handlePageChange"
    >
      <template #cell-status="{ value }">
        <span 
          class="badge" 
          :class="value === 'active' ? 'bg-success' : 'bg-secondary'"
        >
          {{ value === 'active' ? '활성' : '비활성' }}
        </span>
      </template>
      
      <template #cell-created_at="{ value }">
        {{ formatDate(value) }}
      </template>
    </BootstrapTable>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import BootstrapTable from './BootstrapTable.vue'
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'
const EXAMPLES_ENDPOINT = `${API_BASE_URL}/api/v1/examples`

const loading = ref(false)
const tableData = ref([])
const currentPage = ref(1)
const pageSize = ref(10)
const totalItems = ref(0)

// 테이블 컬럼 정의
const columns = [
  {
    key: 'id',
    label: 'ID',
    style: { width: '80px' }
  },
  {
    key: 'name',
    label: '이름'
  },
  {
    key: 'description',
    label: '설명',
    emptyText: '설명 없음'
  },
  {
    key: 'created_at',
    label: '생성일',
    type: 'datetime'
  }
]

const fetchData = async () => {
  loading.value = true
  try {
    const response = await axios.get(EXAMPLES_ENDPOINT, {
      params: {
        skip: (currentPage.value - 1) * pageSize.value,
        limit: pageSize.value
      }
    })
    
    tableData.value = response.data
    // 실제 API에서는 total count를 별도로 받아야 함
    totalItems.value = response.data.length
  } catch (error) {
    console.error('데이터 로드 실패:', error)
    tableData.value = []
    totalItems.value = 0
  } finally {
    loading.value = false
  }
}

const refreshData = () => {
  fetchData()
}

const handleEdit = (item) => {
  console.log('수정:', item)
  alert(`수정: ${item.name}`)
}

const handleDelete = (item) => {
  if (confirm(`"${item.name}"을(를) 삭제하시겠습니까?`)) {
    console.log('삭제:', item)
    // 실제 삭제 API 호출
    fetchData()
  }
}

const handlePageChange = (page) => {
  currentPage.value = page
  fetchData()
}

const formatDate = (dateString) => {
  if (!dateString) return '-'
  return new Date(dateString).toLocaleString('ko-KR')
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped>
.example-table-container {
  margin: 2rem 0;
}
</style>

