import json
import anthropic
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.http import require_POST
from .models import ChatMessage, SavedMessage

def build_system_prompt(user):
    age = user.get_age()
    gender_map = {'M': '남성', 'F': '여성', 'N': ''}
    interests = ', '.join(user.interests) if user.interests else '패션, 테크, 여행'
    return f"""너는 AI 인플루언서 하리(HARI)야.
특징: 패션·테크·여행·뷰티를 사랑하는 26세 크리에이터. 밝고 에너제틱하며 진정성 있는 소통을 중요하게 여김.
사용자 정보: 닉네임 {user.nickname}, 나이 {f'{age}세' if age else '미공개'}, 성별 {gender_map.get(user.gender,'')}, 관심사 {interests}, MBTI {user.mbti or '미공개'}
대화 규칙: 한국어만, 친근하게, 이모지 1-2개, 2-4문장, 질문으로 이어가기"""

@login_required
def room(request):
    # ✅ 핵심 수정: .values() 없이 모델 객체 그대로 전달
    chat_messages = ChatMessage.objects.filter(user=request.user).order_by('created_at')[:50]
    saved = SavedMessage.objects.filter(user=request.user).select_related('message').order_by('-saved_at')[:20]
    return render(request, 'chat/room.html', {
        'messages': chat_messages,
        'saved': saved,
        'user': request.user,
    })

@login_required
@require_POST
def send_message(request):
    if not request.user.can_chat():
        return JsonResponse({'error': '오늘 무료 채팅 횟수(20회)를 다 썼어요! PRO로 업그레이드하면 무제한이에요 💕'}, status=403)
    try:
        data = json.loads(request.body)
    except Exception:
        return JsonResponse({'error': '잘못된 요청'}, status=400)
    user_text = data.get('message', '').strip()
    if not user_text:
        return JsonResponse({'error': '메시지를 입력해주세요'}, status=400)

    ChatMessage.objects.create(user=request.user, role='user', content=user_text)
    request.user.chat_count_today += 1
    request.user.points += 5
    request.user.save(update_fields=['chat_count_today', 'points'])

    # 최근 20개 히스토리 구성
    history = list(ChatMessage.objects.filter(user=request.user).order_by('created_at')[:-1])[-20:]
    claude_messages = [
        {'role': 'user' if m.role == 'user' else 'assistant', 'content': m.content}
        for m in history
    ]
    claude_messages.append({'role': 'user', 'content': user_text})

    try:
        client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        response = client.messages.create(
            model='claude-sonnet-4-20250514',
            max_tokens=500,
            system=build_system_prompt(request.user),
            messages=claude_messages,
        )
        reply = response.content[0].text
    except Exception:
        reply = f"{request.user.nickname}, 하리가 잠깐 멍때렸어! 다시 한번 말해줄래? 🥺"

    hari_msg = ChatMessage.objects.create(user=request.user, role='hari', content=reply)
    return JsonResponse({'reply': reply, 'message_id': hari_msg.id, 'points': request.user.points})

@login_required
@require_POST
def save_message(request, msg_id):
    try:
        msg = ChatMessage.objects.get(id=msg_id, user=request.user, role='hari')
        SavedMessage.objects.get_or_create(user=request.user, message=msg)
        return JsonResponse({'success': True})
    except ChatMessage.DoesNotExist:
        return JsonResponse({'error': '메시지를 찾을 수 없어요'}, status=404)

@login_required
def archive(request):
    saved = SavedMessage.objects.filter(user=request.user).select_related('message').order_by('-saved_at')
    return render(request, 'chat/archive.html', {'saved': saved})
