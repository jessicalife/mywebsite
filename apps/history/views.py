from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import HistoricalEvent


def history_list(request):
    """List all historical events."""
    events = HistoricalEvent.objects.all()
    context = {
        'events': events,
        'active_page': 'history',
    }
    return render(request, 'history/list.html', context)


@require_POST
def history_create(request):
    """Create a new historical event."""
    year = request.POST.get('year', '').strip()
    date = request.POST.get('date', '').strip()
    event = request.POST.get('event', '').strip()
    if year and date and event:
        try:
            HistoricalEvent.objects.create(year=int(year), date=date, event=event)
        except ValueError:
            pass
    return redirect('history_list')


@require_POST
def history_delete(request, event_id):
    """Delete a historical event."""
    event = get_object_or_404(HistoricalEvent, pk=event_id)
    event.delete()
    return redirect('history_list')
