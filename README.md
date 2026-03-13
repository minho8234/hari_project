# HARI AI 인플루언서 플랫폼 🌟

## 빠른 시작 (5분 세팅)

### 1. 패키지 설치
```bash
pip install -r requirements.txt
```

### 2. 환경변수 설정 (.env 또는 터미널에서)
```bash
# Windows
set ANTHROPIC_API_KEY=sk-ant-your-key-here

# Mac/Linux
export ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### 3. DB 초기화
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. 관리자 계정 생성
```bash
python manage.py createsuperuser
```

### 5. 실행
```bash
python manage.py runserver
```

브라우저에서 http://127.0.0.1:8000 열기 🎉

---

## 페이지 구성

| URL | 설명 |
|-----|------|
| `/` | 메인 홈 |
| `/accounts/signup/` | 회원가입 |
| `/accounts/login/` | 로그인 |
| `/accounts/mypage/` | 마이페이지 |
| `/accounts/onboarding/` | 초기 설정 |
| `/accounts/subscribe/` | 구독 플랜 |
| `/chat/` | 1:1 채팅 (Claude AI) |
| `/feed/` | 피드 갤러리 |
| `/gallery/` | 미디어 갤러리 |
| `/schedule/` | 스케줄 캘린더 |
| `/shop/` | 포인트 샵 |
| `/dashboard/` | 관리자 대시보드 (스태프만) |
| `/dashboard/trends/` | AI 트렌드 분석 |
| `/dashboard/fanrank/` | 팬 랭킹 |
| `/admin/` | Django 관리자 |

---

## Claude API 연동

`hari_site/settings.py`에서:
```python
ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY', 'sk-ant-여기에직접입력')
```

---

## Admin에서 콘텐츠 추가

1. http://127.0.0.1:8000/admin/ 접속
2. Feed Posts → 피드 게시물 추가
3. Gallery Items → 갤러리 콘텐츠 추가 (YouTube URL 지원)
4. Schedules → 하리 스케줄 등록
5. Shop Items → 포인트 상점 굿즈 추가
