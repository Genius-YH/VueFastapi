<template>
  <div class="bootstrap-table-container">
    <div class="table-responsive">
      <table class="table table-striped table-hover">
        <thead class="table-dark">
          <tr>
            <th v-for="column in columns" :key="column.key" :style="column.style">
              {{ column.label }}
            </th>
            <th v-if="showActions" class="text-end">작업</th>
          </tr>
        </thead>
        <tbody>
          <tr v-if="loading">
            <td :colspan="columns.length + (showActions ? 1 : 0)" class="text-center py-4">
              <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">로딩 중...</span>
              </div>
            </td>
          </tr>
          <tr v-else-if="items.length === 0">
            <td :colspan="columns.length + (showActions ? 1 : 0)" class="text-center py-4 text-muted">
              데이터가 없습니다.
            </td>
          </tr>
          <tr v-else v-for="(item, index) in items" :key="getItemKey(item, index)">
            <td v-for="column in columns" :key="column.key">
              <slot :name="`cell-${column.key}`" :item="item" :value="getNestedValue(item, column.key)">
                {{ formatValue(getNestedValue(item, column.key), column) }}
              </slot>
            </td>
            <td v-if="showActions" class="text-end">
              <slot name="actions" :item="item" :index="index">
                <button 
                  class="btn btn-sm btn-primary me-1" 
                  @click="$emit('edit', item)"
                  v-if="showEdit"
                >
                  수정
                </button>
                <button 
                  class="btn btn-sm btn-danger" 
                  @click="$emit('delete', item)"
                  v-if="showDelete"
                >
                  삭제
                </button>
              </slot>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
    
    <!-- Pagination -->
    <nav v-if="showPagination && totalPages > 1" aria-label="페이지 네비게이션">
      <ul class="pagination justify-content-center mt-3">
        <li class="page-item" :class="{ disabled: currentPage === 1 }">
          <a class="page-link" href="#" @click.prevent="goToPage(currentPage - 1)">이전</a>
        </li>
        <li 
          v-for="page in visiblePages" 
          :key="page" 
          class="page-item" 
          :class="{ active: page === currentPage }"
        >
          <a class="page-link" href="#" @click.prevent="goToPage(page)">{{ page }}</a>
        </li>
        <li class="page-item" :class="{ disabled: currentPage === totalPages }">
          <a class="page-link" href="#" @click.prevent="goToPage(currentPage + 1)">다음</a>
        </li>
      </ul>
    </nav>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'

const props = defineProps({
  // 테이블 데이터
  items: {
    type: Array,
    default: () => []
  },
  // 컬럼 정의
  columns: {
    type: Array,
    required: true,
    validator: (columns) => {
      return columns.every(col => col.key && col.label)
    }
  },
  // 로딩 상태
  loading: {
    type: Boolean,
    default: false
  },
  // 행 키 함수
  itemKey: {
    type: [String, Function],
    default: 'id'
  },
  // 액션 버튼 표시
  showActions: {
    type: Boolean,
    default: false
  },
  showEdit: {
    type: Boolean,
    default: true
  },
  showDelete: {
    type: Boolean,
    default: true
  },
  // 페이지네이션
  showPagination: {
    type: Boolean,
    default: false
  },
  currentPage: {
    type: Number,
    default: 1
  },
  pageSize: {
    type: Number,
    default: 10
  },
  totalItems: {
    type: Number,
    default: 0
  }
})

const emit = defineEmits(['edit', 'delete', 'page-change'])

// 중첩된 객체 값 가져오기 (예: "user.name")
const getNestedValue = (obj, path) => {
  return path.split('.').reduce((current, prop) => current?.[prop], obj)
}

// 아이템 키 가져오기
const getItemKey = (item, index) => {
  if (typeof props.itemKey === 'function') {
    return props.itemKey(item, index)
  }
  return getNestedValue(item, props.itemKey) ?? index
}

// 값 포맷팅
const formatValue = (value, column) => {
  if (value === null || value === undefined) {
    return column.emptyText || '-'
  }
  
  if (column.formatter && typeof column.formatter === 'function') {
    return column.formatter(value)
  }
  
  if (column.type === 'date' && value) {
    return new Date(value).toLocaleDateString('ko-KR')
  }
  
  if (column.type === 'datetime' && value) {
    return new Date(value).toLocaleString('ko-KR')
  }
  
  if (column.type === 'boolean') {
    return value ? '예' : '아니오'
  }
  
  return value
}

// 페이지네이션 계산
const totalPages = computed(() => {
  return Math.ceil(props.totalItems / props.pageSize)
})

const visiblePages = computed(() => {
  const pages = []
  const maxVisible = 5
  let start = Math.max(1, props.currentPage - Math.floor(maxVisible / 2))
  let end = Math.min(totalPages.value, start + maxVisible - 1)
  
  if (end - start < maxVisible - 1) {
    start = Math.max(1, end - maxVisible + 1)
  }
  
  for (let i = start; i <= end; i++) {
    pages.push(i)
  }
  
  return pages
})

const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value && page !== props.currentPage) {
    emit('page-change', page)
  }
}
</script>

<style scoped>
.bootstrap-table-container {
  background: white;
  border-radius: 8px;
  padding: 1.5rem;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
}

.table {
  margin-bottom: 0;
}

.table thead th {
  border-bottom: 2px solid #dee2e6;
  font-weight: 600;
}

.table tbody tr:hover {
  background-color: #f8f9fa;
}

.spinner-border {
  width: 3rem;
  height: 3rem;
}

.pagination {
  margin-bottom: 0;
}

.page-link {
  cursor: pointer;
}
</style>

