"""
LifeHub URL Configuration.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.home.urls')),
    path('focus/', include('apps.focus.urls')),
    path('history/', include('apps.history.urls')),
    path('lists/', include('apps.lists.urls')),
    path('movies/', include('apps.movies.urls')),
    path('sports/', include('apps.sports.urls')),
    path('ideas/', include('apps.ideas.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
