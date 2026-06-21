"""
Idea model - simple idea inbox for capturing thoughts.
"""
from django.db import models


class Idea(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('archived', 'Archived'),
    ]
    content = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Idea"
        verbose_name_plural = "Ideas"

    def __str__(self):
        return self.content[:80]
