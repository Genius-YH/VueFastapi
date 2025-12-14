# FastAPI Backend

확장 가능한 FastAPI 기반 백엔드 프로젝트입니다.

## 프로젝트 구조

```
.
├── app/
│   ├── __init__.py
│   ├── core/           # 핵심 설정 및 의존성
│   │   ├── __init__.py
│   │   ├── config.py   # 환경 변수 설정
│   │   └── dependencies.py  # 의존성 주입
│   ├── routers/        # API 라우터
│   │   ├── __init__.py
│   │   ├── health.py   # 헬스 체크
│   │   └── example.py  # 예제 라우터
│   ├── services/       # 비즈니스 로직
│   │   ├── __init__.py
│   │   └── example_service.py
│   └── schemas/        # Pydantic 스키마
│       ├── __init__.py
│       ├── common.py   # 공통 스키마
│       └── example.py  # 예제 스키마
├── main.py            # 애플리케이션 진입점
├── requirements.txt   # 패키지 의존성
├── frontend/          # Vue 3 프론트엔드
│   ├── src/
│   │   ├── components/
│   │   │   └── HealthCheckComponent.vue  # Health API 컴포넌트
│   │   ├── App.vue
│   │   └── main.js
│   └── package.json
└── README.md
```

## 설치 및 실행

### 1. 가상 환경 생성 및 활성화

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 2. 패키지 설치

```bash
pip install -r requirements.txt
```

### 3. 환경 변수 설정 (선택사항)

`.env` 파일을 생성하고 필요한 설정을 추가하세요.

### 4. 애플리케이션 실행

```bash
python main.py
```

또는 uvicorn 직접 사용:

```bash
uvicorn main:app --reload
```

## API 문서

서버 실행 후 다음 URL에서 API 문서를 확인할 수 있습니다:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 주요 엔드포인트

- `GET /` - 루트 엔드포인트
- `GET /api/v1/health` - 헬스 체크
- `GET /api/v1/examples` - 예제 목록 조회
- `POST /api/v1/examples` - 예제 생성
- `GET /api/v1/examples/{id}` - 예제 조회
- `PUT /api/v1/examples/{id}` - 예제 수정
- `DELETE /api/v1/examples/{id}` - 예제 삭제

## 확장 방법

### 새로운 도메인 추가하기

1. **Schema 생성** (`app/schemas/your_domain.py`)
   ```python
   from pydantic import BaseModel
   
   class YourDomainCreate(BaseModel):
       name: str
   ```

2. **Service 생성** (`app/services/your_domain_service.py`)
   ```python
   class YourDomainService:
       @classmethod
       def create(cls, data):
           # 비즈니스 로직
           pass
   ```

3. **Router 생성** (`app/routers/your_domain.py`)
   ```python
   from fastapi import APIRouter
   router = APIRouter()
   
   @router.post("")
   async def create_item(data: YourDomainCreate):
       return YourDomainService.create(data)
   ```

4. **Router 등록** (`app/routers/__init__.py`)
   ```python
   from app.routers import your_domain
   api_router.include_router(your_domain.router, prefix="/your-domain", tags=["YourDomain"])
   ```

## 프론트엔드

Vue 3 기반 프론트엔드가 포함되어 있습니다.

### 프론트엔드 실행

```bash
cd frontend
npm install
npm run dev
```

브라우저에서 `http://localhost:3000`으로 접속하세요.

### HealthCheckComponent

`frontend/src/components/HealthCheckComponent.vue`는 FastAPI의 `/api/v1/health` 엔드포인트를 호출하여 서버 상태를 확인하고 표시하는 컴포넌트입니다.

주요 기능:
- 실시간 서버 상태 확인
- 자동 새로고침 기능
- 에러 처리 및 재시도
- 반응형 디자인

## 개발 가이드

- **Schemas**: 요청/응답 데이터 검증 및 직렬화
- **Services**: 비즈니스 로직 처리 (데이터베이스 작업 포함)
- **Routers**: HTTP 요청 처리 및 응답 반환
- **Core**: 공통 설정 및 의존성 관리

