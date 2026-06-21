from django.contrib import admin
from .models import SportsLink

@admin.register(SportsLink)
class SportsLinkAdmin(admin.ModelAdmin):
    list_display = ['title', 'url', 'created_at']
    search_fields = ['title']
