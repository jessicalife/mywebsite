"""
Movie model - personal movie list with TMDB integration hook.
"""
from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=500)
    tmdb_id = models.IntegerField(null=True, blank=True, help_text="TMDB movie ID for API integration")
    overview = models.TextField(null=True, blank=True)
    poster_path = models.CharField(max_length=500, null=True, blank=True)
    release_date = models.CharField(max_length=50, null=True, blank=True)
    vote_average = models.FloatField(null=True, blank=True)
    note = models.TextField(null=True, blank=True, help_text="Personal notes about this movie")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Movie"
        verbose_name_plural = "Movies"

    def __str__(self):
        return self.title

    @property
    def poster_url(self):
        """Get full TMDB poster URL if tmdb_id is available."""
        if self.poster_path:
            return f"https://image.tmdb.org/t/p/w500{self.poster_path}"
        return None
