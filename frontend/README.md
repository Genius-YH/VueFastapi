# Vue 3 Frontend

FastAPI 백엔드와 통신하는 Vue 3 프론트엔드 애플리케이션입니다.

## 설치

```bash
cd frontend
npm install
```

## 개발 서버 실행

```bash
npm run dev
```

브라우저에서 `http://localhost:3000`으로 접속하세요.

## 빌드

```bash
npm run build
```

## 환경 변수

`.env` 파일을 생성하여 API 기본 URL을 설정할 수 있습니다:

```
VITE_API_BASE_URL=http://localhost:8000
```

설정하지 않으면 기본값 `http://localhost:8000`을 사용합니다.

## 주요 기능

- **Bootstrap 5**: Bootstrap CSS 프레임워크가 포함되어 있습니다.
- **BootstrapTable**: 재사용 가능한 Bootstrap 테이블 컴포넌트
  - 컬럼 정의 기반 동적 테이블 생성
  - 로딩 상태 표시
  - 페이지네이션 지원
  - 액션 버튼 (수정/삭제) 지원
  - 커스텀 셀 렌더링 (슬롯 사용)
  - 데이터 포맷팅 (날짜, 불린 등)
  
- **ExampleTable**: BootstrapTable을 사용한 예제 테이블
  - FastAPI `/api/v1/examples` 엔드포인트와 연동
  - CRUD 작업 예제
  
- **HealthCheckComponent**: FastAPI `/api/v1/health` 엔드포인트를 호출하여 서버 상태를 확인하고 표시합니다.
  - 실시간 상태 확인
  - 자동 새로고침 기능
  - 에러 처리
  - Bootstrap 스타일 적용

## 컴포넌트 사용법

### BootstrapTable 사용 예제

```vue
<template>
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
    <!-- 커스텀 셀 렌더링 -->
    <template #cell-status="{ value }">
      <span class="badge bg-success">{{ value }}</span>
    </template>
  </BootstrapTable>
</template>

<script setup>
import BootstrapTable from './components/BootstrapTable.vue'

const columns = [
  { key: 'id', label: 'ID' },
  { key: 'name', label: '이름' },
  { key: 'status', label: '상태' },
  { key: 'created_at', label: '생성일', type: 'datetime' }
]
</script>
```

