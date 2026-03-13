# 🌐 HARI 임시 URL 공유 가이드

## 1단계: Django 서버 실행
```bash
# settings.py에서 ALLOWED_HOSTS 확인 필요
python manage.py runserver 0.0.0.0:8000
```

## 2단계: 외부 공유 URL 생성

### 방법 A - Cloudflare Tunnel (가입 불필요, 가장 쉬움) ✅
```bash
# Windows
npx cloudflared tunnel --url http://localhost:8000

# 또는 bat 파일 실행
share.bat
```
→ `https://xxxx-xxxx.trycloudflare.com` 링크 자동 생성!

### 방법 B - ngrok
```bash
# 1. https://ngrok.com 가입 후 토큰 발급
ngrok config add-authtoken YOUR_TOKEN_HERE

# 2. 터널 시작
ngrok http 8000
```
→ `https://xxxx.ngrok-free.app` 링크 생성

### 방법 C - 같은 와이파이 내 공유
```bash
python manage.py runserver 0.0.0.0:8000
```
→ `http://내IP주소:8000` (ipconfig로 확인)

---

## settings.py ALLOWED_HOSTS 설정

공유 전에 반드시 수정하세요!
```python
# hari_site/settings.py
ALLOWED_HOSTS = ['*']  # 개발용 - 이미 설정되어 있음
```
