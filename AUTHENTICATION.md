# AD OAuth2 인증 가이드

이 프로젝트는 Active Directory (Azure AD) OAuth2 인증을 지원합니다.

## 설정

### 1. 환경 변수 설정

`.env` 파일에 다음 설정을 추가하세요:

```env
# OAuth2 / AD Authentication
OAUTH2_CLIENT_ID=your-azure-ad-client-id
OAUTH2_CLIENT_SECRET=your-azure-ad-client-secret
OAUTH2_REDIRECT_URI=http://localhost:8000/api/v2/authentication/ad/login
OAUTH2_SCOPE=openid profile email

# Security
SECRET_KEY=your-secret-key-for-encryption
SESSION_SECRET_KEY=your-session-secret-key  # Optional, defaults to SECRET_KEY
SESSION_COOKIE_NAME=session_id
SESSION_MAX_AGE=604800  # 7 days in seconds

# Frontend
FRONTEND_URL=http://localhost:3000
```

### 2. Azure AD 앱 등록

1. Azure Portal에서 앱 등록 생성
2. 리디렉션 URI 설정: `http://localhost:8000/api/v2/authentication/ad/login`
3. Client ID와 Client Secret 복사
4. API 권한 설정 (Microsoft Graph - User.Read)

## 인증 흐름

1. 사용자가 보호된 엔드포인트에 접근 시도
2. 인증 미들웨어가 세션 쿠키 확인
3. 세션이 없거나 유효하지 않으면 `/api/v2/authentication/ad/authorize`로 리디렉션
4. Azure AD 로그인 페이지로 리디렉션
5. 사용자 인증 후 `/api/v2/authentication/ad/login`으로 POST 요청
6. 서버가 POST 데이터를 받아 decrypt 처리
7. 사용자 정보 추출 및 세션 생성
8. 세션 쿠키 설정 후 프론트엔드로 리디렉션

## API 엔드포인트

### 인증 시작
```
GET /api/v2/authentication/ad/authorize
```
OAuth2 인증 URL로 리디렉션합니다.

### OAuth2 콜백
```
POST /api/v2/authentication/ad/login
```
OAuth2 제공자가 POST 요청을 보내는 엔드포인트입니다.
- `encrypted_data`: 암호화된 인증 데이터 (decrypt 처리)
- `code`: Authorization code (선택적)

### 인증 상태 확인
```
GET /api/v2/authentication/status
```
현재 인증 상태를 확인합니다.

### 현재 사용자 정보
```
GET /api/v2/authentication/me
```
인증된 사용자의 정보를 반환합니다.

### 로그아웃
```
POST /api/v2/authentication/logout
```
세션을 삭제하고 로그아웃합니다.

## 보호된 엔드포인트 사용

라우터에서 인증이 필요한 엔드포인트에 `get_current_user` 의존성을 사용하세요:

```python
from app.core.dependencies import get_current_user
from app.schemas.auth import SessionInfo

@router.get("/protected")
async def protected_endpoint(user: SessionInfo = Depends(get_current_user)):
    return {"message": f"Hello, {user.email}!"}
```

## 인증 제외 경로

다음 경로는 인증이 필요하지 않습니다:
- `/docs`, `/redoc`, `/openapi.json` - API 문서
- `/api/v1/health` - 헬스 체크
- `/api/v2/authentication/*` - 인증 관련 엔드포인트

## 보안 고려사항

1. **프로덕션 환경**:
   - `SECRET_KEY`를 강력한 랜덤 문자열로 설정
   - `DEBUG=False`로 설정
   - HTTPS 사용 (secure cookies 활성화)

2. **세션 관리**:
   - 세션 쿠키는 HttpOnly로 설정되어 XSS 공격 방지
   - SameSite=Lax로 CSRF 공격 완화
   - 세션 만료 시간 설정

3. **암호화**:
   - OAuth2 응답 데이터는 암호화되어 전송
   - `SecurityService`를 통해 decrypt 처리

## 문제 해결

### 인증 루프 발생
- OAuth2 리디렉션 URI가 정확히 일치하는지 확인
- 세션 쿠키가 제대로 설정되는지 확인

### Decrypt 실패
- `SECRET_KEY`가 올바르게 설정되었는지 확인
- 암호화된 데이터 형식이 올바른지 확인

### CORS 오류
- `FRONTEND_URL`이 올바르게 설정되었는지 확인
- CORS 미들웨어 설정 확인

