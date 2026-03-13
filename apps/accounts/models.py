from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    GENDER_CHOICES = [('M', '남성'), ('F', '여성'), ('N', '선택안함')]
    PLAN_CHOICES = [('free', 'FREE'), ('pro', 'PRO'), ('vip', 'VIP')]

    nickname = models.CharField(max_length=30, verbose_name='닉네임')
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='N')
    birth_year = models.IntegerField(null=True, blank=True, verbose_name='출생연도')
    avatar = models.CharField(max_length=10, default='😊')
    interests = models.JSONField(default=list, verbose_name='관심사')
    mbti = models.CharField(max_length=4, blank=True)
    plan = models.CharField(max_length=10, choices=PLAN_CHOICES, default='free')
    points = models.IntegerField(default=0)
    chat_count_today = models.IntegerField(default=0)
    profile_bg = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def get_age(self):
        from datetime import date
        if self.birth_year:
            return date.today().year - self.birth_year
        return None

    def get_fan_level(self):
        if self.points >= 8000: return ('💎', '다이아')
        if self.points >= 5000: return ('🔮', '플래티넘')
        if self.points >= 2000: return ('🥇', '골드')
        if self.points >= 500: return ('🥈', '실버')
        return ('🥉', '브론즈')

    def can_chat(self):
        if self.plan in ['pro', 'vip']:
            return True
        return self.chat_count_today < 20

    class Meta:
        verbose_name = '사용자'


class Subscription(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    plan = models.CharField(max_length=10)
    started_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = '구독'


class PaymentHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.CharField(max_length=100)
    amount = models.IntegerField()
    paid_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='완료')

    class Meta:
        verbose_name = '결제내역'
        ordering = ['-paid_at']
