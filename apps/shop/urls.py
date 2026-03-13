from django.urls import path
from . import views
app_name = 'shop'
urlpatterns = [
    path('', views.shop_list, name='list'),
    path('<int:pk>/buy/', views.buy_item, name='buy'),
]
