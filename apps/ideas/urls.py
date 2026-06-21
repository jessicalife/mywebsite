from django.urls import path
from . import views

urlpatterns = [
    path('', views.idea_list, name='idea_list'),
    path('create/', views.idea_create, name='idea_create'),
    path('<int:idea_id>/toggle/', views.idea_toggle_status, name='idea_toggle_status'),
    path('<int:idea_id>/delete/', views.idea_delete, name='idea_delete'),
]
