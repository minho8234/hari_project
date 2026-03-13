#!/bin/bash
echo "================================================"
echo "  HARI - 임시 URL 공유 설정"
echo "================================================"
echo ""
echo "Django 서버가 실행 중이어야 해요!"
echo ""
echo "[방법 1] Cloudflare (추천, 가입 불필요)"
echo "[방법 2] ngrok"
echo ""
read -p "선택 (1/2): " choice
if [ "$choice" = "1" ]; then
    echo "Cloudflare Tunnel 시작..."
    npx cloudflared tunnel --url http://localhost:8000
else
    echo "ngrok 시작..."
    ngrok http 8000
fi
