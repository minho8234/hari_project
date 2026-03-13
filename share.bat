@echo off
echo ================================================
echo   HARI - 임시 URL 공유 설정
echo ================================================
echo.
echo [방법 1] Cloudflare Tunnel (가입 불필요, 추천!)
echo   npx cloudflared tunnel --url http://localhost:8000
echo.
echo [방법 2] ngrok (ngrok.com 가입 후)
echo   ngrok http 8000
echo.
echo 지금 Cloudflare로 시작하려면 1번을, ngrok은 2번을 누르세요.
echo.
set /p choice="선택 (1/2): "
if "%choice%"=="1" (
    echo.
    echo Cloudflare Tunnel 시작 중...
    echo Django 서버가 8000 포트에서 실행 중인지 확인하세요!
    echo.
    npx cloudflared tunnel --url http://localhost:8000
) else (
    echo.
    echo ngrok 시작 중...
    ngrok http 8000
)
