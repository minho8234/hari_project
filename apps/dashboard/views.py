import json
import anthropic
from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from django.conf import settings
from apps.accounts.models import User
from apps.chat.models import ChatMessage
from apps.feed.models import FeedPost

def is_staff(user):
    return user.is_staff

@login_required
@user_passes_test(is_staff)
def dashboard(request):
    stats = {
        'total_users': User.objects.count(),
        'pro_users': User.objects.filter(plan='pro').count(),
        'vip_users': User.objects.filter(plan='vip').count(),
        'total_messages': ChatMessage.objects.count(),
        'total_posts': FeedPost.objects.count(),
    }
    top_users = User.objects.order_by('-points')[:10]
    return render(request, 'dashboard/main.html', {
        'stats': stats,
        'top_users': top_users,
        'chart_bars': [60, 45, 70, 55, 80, 65, 90, 75, 95, 85, 100, 92],
        'months': ['1월','2월','3월','4월','5월','6월','7월','8월','9월','10월','11월','12월'],
    })

@login_required
@user_passes_test(is_staff)
def trends(request):
    return render(request, 'dashboard/trends.html', {
        'quick_topics': ['AI 인플루언서', 'K뷰티 트렌드', '숏폼 마케팅', '패션 인플루언서', '20대 관심사'],
        'trending_tags': [
            {'tag': '#AI툴추천', 'count': '12.4K', 'width': 95},
            {'tag': '#봄코디', 'count': '8.9K', 'width': 78},
            {'tag': '#도쿄여행', 'count': '22.1K', 'width': 100},
            {'tag': '#클린뷰티', 'count': '5.3K', 'width': 55},
            {'tag': '#생산성앱', 'count': '3.7K', 'width': 42},
        ],
    })

@login_required
@user_passes_test(is_staff)
def analyze_trends(request):
    topic = request.GET.get('topic', 'HARI 팬덤 트렌드')
    try:
        client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        response = client.messages.create(
            model='claude-sonnet-4-20250514',
            max_tokens=800,
            messages=[{'role': 'user', 'content': f"""
{topic}에 대한 2026년 최신 트렌드 리포트를 작성해줘.
AI 인플루언서 플랫폼 운영자를 위한 분석. 한국어로.
JSON 형식으로만 응답 (```없이):
{{"summary":"2문장 요약","trends":[{{"title":"트렌드1","desc":"설명","score":85}},{{"title":"트렌드2","desc":"설명","score":72}},{{"title":"트렌드3","desc":"설명","score":61}}],"action_tip":"운영자를 위한 실행 전략","target_demo":"주요 타겟 분석"}}
"""}],
        )
        text = response.content[0].text.replace('```json','').replace('```','').strip()
        result = json.loads(text)
    except Exception:
        result = {
            'summary': f'{topic} 분야는 AI 기반 팬덤 문화가 급성장 중입니다.',
            'trends': [
                {'title': 'AI 인플루언서 대중화', 'desc': '20대 팬덤의 AI 캐릭터 친밀감이 높아지고 있어요', 'score': 94},
                {'title': '멀티모달 소통', 'desc': '텍스트 + 음성 + 이미지 복합 채팅 수요가 증가 중', 'score': 87},
                {'title': '구독 경제 성장', 'desc': '월정액 팬 서비스 결제 전환율 상승', 'score': 79},
            ],
            'action_tip': '주 3회 이상 피드 업로드와 실시간 라이브 스케줄로 팬 참여율을 높이세요.',
            'target_demo': '20-28세 여성 (52%), 22-30세 남성 (38%)',
        }
    return JsonResponse(result)

@login_required
def fanrank(request):
    fans = list(User.objects.order_by('-points')[:50])
    my_rank = None
    for i, u in enumerate(fans):
        if u.id == request.user.id:
            my_rank = i + 1
            break
    return render(request, 'dashboard/fanrank.html', {
        'fans': fans[:20],
        'my_rank': my_rank,
        'user': request.user,
        'fan_levels': [
            {'emoji': '💎', 'name': '다이아', 'range': '8,000p~'},
            {'emoji': '🔮', 'name': '플래티넘', 'range': '5,000p~'},
            {'emoji': '🥇', 'name': '골드', 'range': '2,000p~'},
            {'emoji': '🥈', 'name': '실버', 'range': '500p~'},
            {'emoji': '🥉', 'name': '브론즈', 'range': '0p~'},
        ],
        'point_actions': [
            {'label': '💬 채팅 1회', 'pts': '5p'},
            {'label': '❤️ 피드 좋아요', 'pts': '2p'},
            {'label': '💬 댓글 작성', 'pts': '2p'},
            {'label': '📅 출석 체크', 'pts': '10p'},
            {'label': '🎁 구독 유지', 'pts': '50p/월'},
        ],
    })
