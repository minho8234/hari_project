import json
import calendar
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Schedule

@login_required
def schedule_view(request):
    today = timezone.now().date()
    year, month = 2026, 3

    cal = calendar.monthcalendar(year, month)
    weekdays = ['월', '화', '수', '목', '금', '토', '일']

    schedules = Schedule.objects.filter(start_date__year=year, start_date__month=month)
    sched_map = {}
    for s in schedules:
        day = s.start_date.day
        if day not in sched_map:
            sched_map[day] = []
        sched_map[day].append({
            'title': s.title,
            'type': s.schedule_type,
            'is_highlight': s.is_highlight,
        })

    # JSON으로 직렬화해서 템플릿 JS에 전달
    sched_map_json = json.dumps(sched_map, ensure_ascii=False)

    upcoming = Schedule.objects.filter(start_date__gte=today).order_by('start_date')[:10]

    return render(request, 'schedule/calendar.html', {
        'cal': cal,
        'month_name': '2026년 3월',
        'weekdays': weekdays,
        'sched_map': sched_map,
        'sched_map_json': sched_map_json,
        'today': today,
        'upcoming': upcoming,
        'year': year,
        'month': month,
    })
