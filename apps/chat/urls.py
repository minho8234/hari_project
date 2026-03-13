from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('', views.room, name='room'),
    path('send/', views.send_message, name='send'),
    path('save/<int:msg_id>/', views.save_message, name='save'),
    path('archive/', views.archive, name='archive'),
]
