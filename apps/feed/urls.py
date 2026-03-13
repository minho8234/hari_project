from django.urls import path
from . import views
app_name = 'feed'
urlpatterns = [
    path('', views.feed_list, name='list'),
    path('upload/', views.feed_upload, name='upload'),
    path('<int:pk>/', views.feed_detail, name='detail'),
    path('<int:pk>/like/', views.like_post, name='like'),
]
