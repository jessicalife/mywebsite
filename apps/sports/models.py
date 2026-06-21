"""
SportsLink model - simple bookmark system for sports links.
"""
from django.db import models


class SportsLink(models.Model):
    title = models.CharField(max_length=255)
    url = models.URLField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Sports Link"
        verbose_name_plural = "Sports Links"

    def __str__(self):
        return self.title
