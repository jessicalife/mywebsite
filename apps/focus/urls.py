from django.urls import path
from . import views

urlpatterns = [
    path('', views.focus_list, name='focus_list'),
    path('create/', views.focus_create, name='focus_create'),
    path('<int:item_id>/toggle-day/<int:day_number>/', views.focus_toggle_day, name='focus_toggle_day'),
    path('<int:item_id>/complete/', views.focus_complete, name='focus_complete'),
    path('<int:item_id>/delete/', views.focus_delete, name='focus_delete'),
]
