from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Idea


def idea_list(request):
    """List all ideas."""
    ideas_open = Idea.objects.filter(status='open')
    ideas_archived = Idea.objects.filter(status='archived')
    context = {
        'ideas_open': ideas_open,
        'ideas_archived': ideas_archived,
        'active_page': 'ideas',
    }
    return render(request, 'ideas/list.html', context)


@require_POST
def idea_create(request):
    """Create a new idea."""
    content = request.POST.get('content', '').strip()
    if content:
        Idea.objects.create(content=content)
    return redirect('idea_list')


@require_POST
def idea_toggle_status(request, idea_id):
    """Toggle idea between open and archived."""
    idea = get_object_or_404(Idea, pk=idea_id)
    idea.status = 'archived' if idea.status == 'open' else 'open'
    idea.save()
    return redirect('idea_list')


@require_POST
def idea_delete(request, idea_id):
    """Delete an idea."""
    idea = get_object_or_404(Idea, pk=idea_id)
    idea.delete()
    return redirect('idea_list')
