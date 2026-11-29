from django.urls import path
from . import views

app_name = 'pokemon'

urlpatterns = [
    path('', views.index, name='index'),
    path('battle/', views.battle, name='battle'),
]