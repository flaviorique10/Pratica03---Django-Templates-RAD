from django.urls import path
from . import views

urlpatterns = [
    path('welcome/', views.welcome),
    path('eco/<str:texto>/', views.eco),
    path('info/', views.info),
    path('home/', views.home, name='home'),
    path('contato/<str:telefone>/', views.contato, name='contato'),
]