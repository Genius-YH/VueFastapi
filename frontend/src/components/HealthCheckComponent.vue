<template>
  <div class="health-check">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h5 class="mb-0">서버 상태 확인</h5>
      <button 
        @click="checkHealth" 
        :disabled="loading"
        class="btn btn-primary btn-sm"
      >
        <span v-if="loading" class="spinner-border spinner-border-sm me-2" role="status"></span>
        {{ loading ? '확인 중...' : '새로고침' }}
      </button>
    </div>

    <div v-if="loading" class="text-center py-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">로딩 중...</span>
      </div>
      <p class="mt-3 text-muted">서버 상태를 확인하는 중...</p>
    </div>

    <div v-else-if="error" class="alert alert-danger text-center">
      <div class="fs-1 mb-2">⚠️</div>
      <h5 class="alert-heading">연결 오류</h5>
      <p class="mb-3">{{ error }}</p>
      <button @click="checkHealth" class="btn btn-danger">다시 시도</button>
    </div>

    <div v-else-if="healthData" class="health-info">
      <div class="text-center mb-4">
        <span 
          class="badge fs-6 px-3 py-2" 
          :class="statusClass"
        >
          <span class="spinner-grow spinner-grow-sm me-2" role="status"></span>
          {{ healthData.status.toUpperCase() }}
        </span>
      </div>
      
      <div class="list-group">
        <div class="list-group-item">
          <div class="d-flex w-100 justify-content-between">
            <strong class="mb-1">상태 메시지</strong>
            <span>{{ healthData.message }}</span>
          </div>
        </div>
        
        <div v-if="healthData.version" class="list-group-item">
          <div class="d-flex w-100 justify-content-between">
            <strong class="mb-1">버전</strong>
            <span>{{ healthData.version }}</span>
          </div>
        </div>
        
        <div class="list-group-item">
          <div class="d-flex w-100 justify-content-between">
            <strong class="mb-1">마지막 확인</strong>
            <small>{{ lastChecked }}</small>
          </div>
        </div>
      </div>
    </div>

    <div v-else class="text-center py-4 text-muted">
      <p>서버 상태를 확인하려면 새로고침 버튼을 클릭하세요.</p>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'
const HEALTH_ENDPOINT = `${API_BASE_URL}/api/v1/health`

const loading = ref(false)
const error = ref(null)
const healthData = ref(null)
const lastChecked = ref(null)

const statusClass = computed(() => {
  if (!healthData.value) return 'bg-secondary'
  return healthData.value.status === 'healthy' ? 'bg-success' : 'bg-danger'
})

const formatTime = (date) => {
  return new Intl.DateTimeFormat('ko-KR', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
  }).format(date)
}

const checkHealth = async () => {
  loading.value = true
  error.value = null
  
  try {
    const response = await axios.get(HEALTH_ENDPOINT, {
      timeout: 5000,
    })
    
    healthData.value = response.data
    lastChecked.value = formatTime(new Date())
  } catch (err) {
    if (err.response) {
      // 서버가 응답했지만 에러 상태 코드
      error.value = `서버 오류: ${err.response.status} - ${err.response.statusText}`
    } else if (err.request) {
      // 요청이 전송되었지만 응답이 없음
      error.value = '서버에 연결할 수 없습니다. 서버가 실행 중인지 확인하세요.'
    } else {
      // 요청 설정 중 오류 발생
      error.value = `요청 오류: ${err.message}`
    }
    healthData.value = null
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  checkHealth()
})
</script>

<style scoped>
.health-check {
  width: 100%;
}
</style>

