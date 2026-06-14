from django.urls import path
from . import views

urlpatterns = [
    # Пустой путь означает главную страницу приложения
    path('', views.index, name='index'),
]
