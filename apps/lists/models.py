"""
List and ListItem models - simple checklist system.
"""
from django.db import models


class List(models.Model):
    title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "List"
        verbose_name_plural = "Lists"

    def __str__(self):
        return self.title

    def item_count(self):
        return self.items.count()

    def done_count(self):
        return self.items.filter(is_done=True).count()


class ListItem(models.Model):
    list = models.ForeignKey(List, on_delete=models.CASCADE, related_name='items')
    content = models.CharField(max_length=500)
    is_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['is_done', '-created_at']
        verbose_name = "List Item"
        verbose_name_plural = "List Items"

    def __str__(self):
        return self.content[:60]
