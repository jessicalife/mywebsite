from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_index, name='list_index'),
    path('create/', views.list_create, name='list_create'),
    path('<int:list_id>/', views.list_detail, name='list_detail'),
    path('<int:list_id>/delete/', views.list_delete, name='list_delete'),
    path('<int:list_id>/add-item/', views.list_item_create, name='list_item_create'),
    path('item/<int:item_id>/toggle/', views.list_item_toggle, name='list_item_toggle'),
    path('item/<int:item_id>/delete/', views.list_item_delete, name='list_item_delete'),
]
