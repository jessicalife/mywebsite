from django.urls import path
from . import views

urlpatterns = [
    path('', views.history_list, name='history_list'),
    path('create/', views.history_create, name='history_create'),
    path('<int:event_id>/delete/', views.history_delete, name='history_delete'),
]
