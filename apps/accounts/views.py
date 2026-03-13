from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User, PaymentHistory
from .forms import SignupForm, LoginForm, ProfileForm

PLANS = {
    'free': {'name': 'FREE', 'price': 0},
    'pro': {'name': 'PRO', 'price': 9900},
    'vip': {'name': 'VIP', 'price': 29900},
}

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'환영해요, {user.nickname}! 하리가 기다리고 있어요 🌟')
            return redirect('accounts:onboarding')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(username=form.cleaned_data['username'], password=form.cleaned_data['password'])
            if user:
                login(request, user)
                return redirect(request.GET.get('next', '/'))
            else:
                messages.error(request, '아이디 또는 비밀번호가 틀렸어요')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def mypage(request):
    payments = PaymentHistory.objects.filter(user=request.user)[:10]
    fan_level = request.user.get_fan_level()
    return render(request, 'accounts/mypage.html', {'user': request.user, 'payments': payments, 'fan_level': fan_level, 'plans': PLANS})

@login_required
def onboarding(request):
    if request.method == 'POST':
        user = request.user
        user.interests = request.POST.getlist('interests')
        user.mbti = request.POST.get('mbti', '')
        user.avatar = request.POST.get('avatar', '😊')
        user.save()
        messages.success(request, '설정 완료! 하리가 반가워하고 있어요 💕')
        return redirect('chat:room')
    context = {
        'interests': ['패션','뷰티','테크','AI','여행','음악','게임','요리','운동','독서','영화','사진','인테리어','재테크'],
        'mbti_list': ['ENFP','INFP','ENTP','INTP','ENFJ','INFJ','ENTJ','INTJ','ESFP','ISFP','ESTP','ISTP','ESFJ','ISFJ','ESTJ','ISTJ'],
        'avatars': ['😊','😎','🌸','✨','🎨','🎵','🏄','🦋','🌙','⚡','🍀','🌈'],
    }
    return render(request, 'accounts/onboarding.html', context)

@login_required
def profile_edit(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, '프로필이 업데이트됐어요!')
            return redirect('accounts:mypage')
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'accounts/profile_edit.html', {'form': form})

@login_required
def subscribe(request):
    if request.method == 'POST':
        plan = request.POST.get('plan')
        if plan in PLANS and plan != 'free':
            request.user.plan = plan
            request.user.save()
            PaymentHistory.objects.create(user=request.user, item=f'{PLANS[plan]["name"]} 월간 구독', amount=PLANS[plan]['price'], status='완료')
            messages.success(request, f'{PLANS[plan]["name"]} 플랜으로 업그레이드됐어요! 🎉')
        return redirect('accounts:mypage')
    return render(request, 'accounts/subscribe.html', {'plans': PLANS, 'current': request.user.plan})
