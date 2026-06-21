from django.contrib import admin
from .models import HistoricalEvent


@admin.register(HistoricalEvent)
class HistoricalEventAdmin(admin.ModelAdmin):
    list_display = ['year', 'date', 'event_preview', 'source', 'created_at']
    list_filter = ['source', 'year']
    search_fields = ['event', 'date']

    def event_preview(self, obj):
        return obj.event[:80]
    event_preview.short_description = 'Event'
