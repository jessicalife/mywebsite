from django.contrib import admin
from .models import FocusItem, FocusCheck

class FocusCheckInline(admin.TabularInline):
    model = FocusCheck
    extra = 0
    readonly_fields = ['checked_at']

@admin.register(FocusItem)
class FocusItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'created_at', 'completion_pct']
    list_filter = ['status']
    search_fields = ['title']
    inlines = [FocusCheckInline]

    def completion_pct(self, obj):
        return f"{obj.completion_percentage()}%"
    completion_pct.short_description = 'Progress'

@admin.register(FocusCheck)
class FocusCheckAdmin(admin.ModelAdmin):
    list_display = ['focus_item', 'day_number', 'is_checked', 'checked_at']
    list_filter = ['is_checked']
