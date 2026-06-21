"""
FocusItem model - habit tracking with 21-day check grid.
Each FocusItem gets 21 FocusCheck entries when created.
"""
from django.db import models
from django.utils import timezone


class FocusItem(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
    ]
    title = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Focus Item"
        verbose_name_plural = "Focus Items"

    def __str__(self):
        return self.title

    def completion_percentage(self):
        """Return percentage of 21-day grid completed."""
        total = self.checks.count()
        if total == 0:
            return 0
        done = self.checks.filter(is_checked=True).count()
        return int((done / total) * 100)


class FocusCheck(models.Model):
    """Individual day check in the 21-day grid for a focus item."""
    focus_item = models.ForeignKey(
        FocusItem,
        on_delete=models.CASCADE,
        related_name='checks'
    )
    day_number = models.IntegerField()  # 1-21
    is_checked = models.BooleanField(default=False)
    checked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['day_number']
        unique_together = ['focus_item', 'day_number']
        verbose_name = "Focus Check"
        verbose_name_plural = "Focus Checks"

    def __str__(self):
        return f"{self.focus_item.title} - Day {self.day_number}"
