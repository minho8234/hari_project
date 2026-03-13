import uuid
from django.shortcuts import render
from django.contrib.auth import login
from apps.accounts.models import User

def home(request):
    if not request.user.is_authenticated:
        try:
            # 로그인 창 건너뛰기: 사이트 접속 시 자동으로 임시 게스트 계정 발급
            guest_name = "guest_" + str(uuid.uuid4())[:8]
            user = User.objects.create_user(
                username=guest_name,
                password=guest_name,
                nickname="방문자",
                plan='free'
            )
            login(request, user)
        except Exception:
            pass
    return render(request, 'home.html')
