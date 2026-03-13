from django.core.management.base import BaseCommand
from apps.schedule.models import Schedule
import datetime

class Command(BaseCommand):
    help = '기본 스케줄 데이터 생성'

    def handle(self, *args, **kwargs):
        schedules = [
            {'title': '📸 화보촬영', 'description': '봄 시즌 화보 촬영 🌸 새로운 룩 공개 예정!', 'schedule_type': 'personal', 'start_date': datetime.date(2026, 3, 11), 'is_highlight': True},
            {'title': '💻 기말고사', 'description': '다들 공부하고 있지? 하리도 같이 벼락치기 중ㅎㅎ', 'schedule_type': 'personal', 'start_date': datetime.date(2026, 3, 18), 'is_highlight': False},
            {'title': '🔴 LIVE 방송', 'description': '금요일 밤 8시 팬들과 함께하는 라이브! Q&A 있어요', 'schedule_type': 'live', 'start_date': datetime.date(2026, 3, 20), 'start_time': datetime.time(20, 0), 'is_highlight': True},
            {'title': '🎬 유튜브 업로드', 'description': '이번 달 화보 비하인드 영상 공개 예정', 'schedule_type': 'release', 'start_date': datetime.date(2026, 3, 25), 'is_highlight': False},
            {'title': '🌸 팬미팅', 'description': '오프라인 팬미팅! 선착순 50명 신청 중', 'schedule_type': 'event', 'start_date': datetime.date(2026, 3, 28), 'start_time': datetime.time(14, 0), 'is_highlight': True},
        ]
        for data in schedules:
            Schedule.objects.get_or_create(
                title=data['title'],
                start_date=data['start_date'],
                defaults=data,
            )
        self.stdout.write(self.style.SUCCESS('✅ 스케줄 데이터 생성 완료!'))
