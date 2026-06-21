from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import SportsLink


def sports_list(request):
    """List all sports links."""
    links = SportsLink.objects.all()
    context = {
        'links': links,
        'active_page': 'sports',
    }
    return render(request, 'sports/list.html', context)


@require_POST
def sports_create(request):
    """Add a new sports link."""
    title = request.POST.get('title', '').strip()
    url = request.POST.get('url', '').strip()
    if title and url:
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        SportsLink.objects.create(title=title, url=url)
    return redirect('sports_list')


@require_POST
def sports_delete(request, link_id):
    """Delete a sports link."""
    link = get_object_or_404(SportsLink, pk=link_id)
    link.delete()
    return redirect('sports_list')
