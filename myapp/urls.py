from django.urls import path
from . import views

urlpatterns = [
    path('', views.player_list, name='player_list'),
    path('add/', views.createplayer, name='createplayer'),
    path('edit/<int:pk>/', views.updateplayer, name='updateplayer'),
    path('delete/<int:pk>/', views.deleteplayer, name='deleteplayer'),
]