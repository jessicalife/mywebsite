from django.contrib import admin
from .models import List, ListItem

class ListItemInline(admin.TabularInline):
    model = ListItem
    extra = 0

@admin.register(List)
class ListAdmin(admin.ModelAdmin):
    list_display = ['title', 'item_count', 'done_count', 'created_at']
    search_fields = ['title']
    inlines = [ListItemInline]

@admin.register(ListItem)
class ListItemAdmin(admin.ModelAdmin):
    list_display = ['content', 'list', 'is_done', 'created_at']
    list_filter = ['is_done', 'list']
    search_fields = ['content']
