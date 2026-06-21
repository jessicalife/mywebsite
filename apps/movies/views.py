from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.views.decorators.http import require_POST
from .models import Movie
import requests


def movie_list(request):
    """List all saved movies."""
    movies = Movie.objects.all()
    context = {
        'movies': movies,
        'active_page': 'movies',
        'tmdb_configured': bool(settings.TMDB_API_KEY),
    }
    return render(request, 'movies/list.html', context)


@require_POST
def movie_add(request):
    """Add a movie manually."""
    title = request.POST.get('title', '').strip()
    note = request.POST.get('note', '').strip()
    if title:
        Movie.objects.create(title=title, note=note or None)
    return redirect('movie_list')


@require_POST
def movie_delete(request, movie_id):
    """Delete a movie."""
    movie = get_object_or_404(Movie, pk=movie_id)
    movie.delete()
    return redirect('movie_list')


def movie_of_the_day(request):
    """Movie of the Day - TMDB API integration placeholder."""
    movie_data = None
    error = None
    
    if settings.TMDB_API_KEY:
        try:
            # TMDB API call for trending movie of the day
            url = f"{settings.TMDB_BASE_URL}/trending/movie/day"
            resp = requests.get(url, params={'api_key': settings.TMDB_API_KEY}, timeout=5)
            if resp.status_code == 200:
                data = resp.json()
                if data.get('results'):
                    movie_data = data['results'][0]
            else:
                error = f"TMDB API returned status {resp.status_code}"
        except Exception as e:
            error = str(e)
    
    context = {
        'movie_data': movie_data,
        'error': error,
        'tmdb_configured': bool(settings.TMDB_API_KEY),
    }
    return render(request, 'movies/movie_of_day.html', context)
