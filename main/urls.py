from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.indexpage, name='index'),
    path('index/', views.indexpage, name='index-legacy'),
    path('inven/', views.cafe, name='inven'),
    path('orders/', views.ordermanagement, name='orders'),
    path('billing/', views.billing, name='billing'),
    path('login/', views.loginpage, name='login'),
]