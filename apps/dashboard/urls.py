from django.urls import path
from . import views
app_name = 'dashboard'
urlpatterns = [
    path('', views.dashboard, name='main'),
    path('trends/', views.trends, name='trends'),
    path('trends/analyze/', views.analyze_trends, name='analyze'),
    path('fanrank/', views.fanrank, name='fanrank'),
]
