from django.contrib import admin
from .models import Movie

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'tmdb_id', 'vote_average', 'release_date', 'created_at']
    search_fields = ['title', 'overview']
