from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import List, ListItem


def list_index(request):
    """Show all lists."""
    lists = List.objects.all()
    context = {
        'lists': lists,
        'active_page': 'lists',
    }
    return render(request, 'lists/index.html', context)


def list_detail(request, list_id):
    """Show a single list with its items."""
    lst = get_object_or_404(List, pk=list_id)
    items = lst.items.all()
    context = {
        'list': lst,
        'items': items,
        'active_page': 'lists',
    }
    return render(request, 'lists/detail.html', context)


@require_POST
def list_create(request):
    """Create a new list."""
    title = request.POST.get('title', '').strip()
    if title:
        List.objects.create(title=title)
    return redirect('list_index')


@require_POST
def list_delete(request, list_id):
    """Delete a list."""
    lst = get_object_or_404(List, pk=list_id)
    lst.delete()
    return redirect('list_index')


@require_POST
def list_item_create(request, list_id):
    """Add an item to a list."""
    lst = get_object_or_404(List, pk=list_id)
    content = request.POST.get('content', '').strip()
    if content:
        ListItem.objects.create(list=lst, content=content)
    return redirect('list_detail', list_id=list_id)


@require_POST
def list_item_toggle(request, item_id):
    """Toggle item done status (AJAX)."""
    item = get_object_or_404(ListItem, pk=item_id)
    item.is_done = not item.is_done
    item.completed_at = timezone.now() if item.is_done else None
    item.save()
    return JsonResponse({
        'success': True,
        'is_done': item.is_done,
        'done_count': item.list.done_count(),
        'total_count': item.list.item_count(),
    })


@require_POST
def list_item_delete(request, item_id):
    """Delete an item from a list."""
    item = get_object_or_404(ListItem, pk=item_id)
    list_id = item.list_id
    item.delete()
    return redirect('list_detail', list_id=list_id)
