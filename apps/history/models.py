"""
HistoricalEvent model - tracks important historical events and completed focus items.
"""
from django.db import models


class HistoricalEvent(models.Model):
    year = models.IntegerField()
    date = models.CharField(max_length=50, help_text="Date string (e.g., 'June 20', '2024-06-20')")
    event = models.TextField()
    source = models.CharField(
        max_length=50,
        default='manual',
        help_text="Source: 'manual', 'focus_completed', 'excel_import'"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-year', '-created_at']
        verbose_name = "Historical Event"
        verbose_name_plural = "Historical Events"

    def __str__(self):
        return f"{self.year} - {self.date}: {self.event[:60]}"
