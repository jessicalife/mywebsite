from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('add/', views.movie_add, name='movie_add'),
    path('<int:movie_id>/delete/', views.movie_delete, name='movie_delete'),
    path('movie-of-the-day/', views.movie_of_the_day, name='movie_of_the_day'),
]
