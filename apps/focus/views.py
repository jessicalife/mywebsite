from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import FocusItem, FocusCheck
from apps.history.models import HistoricalEvent


def focus_list(request):
    """List all focus items with their 21-day check grids."""
    items = FocusItem.objects.all().order_by('-created_at')
    context = {
        'items': items,
        'active_page': 'focus',
    }
    return render(request, 'focus/list.html', context)


@require_POST
def focus_create(request):
    """Create a new focus item with 21-day check grid."""
    title = request.POST.get('title', '').strip()
    if title:
        item = FocusItem.objects.create(title=title)
        # Auto-generate 21-day check grid
        for day in range(1, 22):
            FocusCheck.objects.create(focus_item=item, day_number=day)
    return redirect('focus_list')


@require_POST
def focus_toggle_day(request, item_id, day_number):
    """Toggle a specific day in the 21-day grid."""
    check = get_object_or_404(FocusCheck, focus_item_id=item_id, day_number=day_number)
    check.is_checked = not check.is_checked
    check.checked_at = timezone.now() if check.is_checked else None
    check.save()
    return JsonResponse({
        'success': True,
        'is_checked': check.is_checked,
        'day_number': day_number,
        'completion_pct': check.focus_item.completion_percentage(),
    })


@require_POST
def focus_complete(request, item_id):
    """Mark focus item as completed and move to HistoricalEvent."""
    item = get_object_or_404(FocusItem, pk=item_id)
    item.status = 'completed'
    item.completed_at = timezone.now()
    item.save()
    
    # Create a HistoricalEvent from this focus item
    today = timezone.now().strftime('%B %d, %Y')
    completed_days = item.checks.filter(is_checked=True).count()
    HistoricalEvent.objects.create(
        year=timezone.now().year,
        date=today,
        event=f"✅ Completed focus: {item.title} ({completed_days}/21 days checked in)",
        source='focus_completed'
    )
    
    return redirect('focus_list')


@require_POST
def focus_delete(request, item_id):
    """Delete a focus item."""
    item = get_object_or_404(FocusItem, pk=item_id)
    item.delete()
    return redirect('focus_list')
