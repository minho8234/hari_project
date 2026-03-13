from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

INTERESTS = ['패션','뷰티','테크','AI','여행','음악','게임','요리','운동','독서','영화','사진']

class SignupForm(UserCreationForm):
    nickname = forms.CharField(max_length=30, label='닉네임')
    email = forms.EmailField(label='이메일')
    gender = forms.ChoiceField(choices=[('M','남성'),('F','여성'),('N','선택안함')], label='성별')
    birth_year = forms.IntegerField(min_value=1950, max_value=2010, label='출생연도', required=False)

    class Meta:
        model = User
        fields = ['username', 'nickname', 'email', 'gender', 'birth_year', 'password1', 'password2']

class LoginForm(forms.Form):
    username = forms.CharField(label='아이디')
    password = forms.CharField(widget=forms.PasswordInput, label='비밀번호')

class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['nickname', 'email', 'gender', 'birth_year', 'avatar', 'mbti']
