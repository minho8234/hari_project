import os
from django.core.wsgi import get_wsgi_application
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hari_site.settings')
application = get_wsgi_application()

# Render 등 서버 시작 시 자동 DB 테이블 생성 안전 보장
try:
    call_command('migrate', interactive=False)
except Exception as e:
    print(f"Auto-migration failed: {e}")
    