from django.urls import path
from . import views

urlpatterns = [
    path('', views.sports_list, name='sports_list'),
    path('create/', views.sports_create, name='sports_create'),
    path('<int:link_id>/delete/', views.sports_delete, name='sports_delete'),
]
