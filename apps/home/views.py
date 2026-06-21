from datetime import datetime
from django.shortcuts import render
from apps.history.models import HistoricalEvent
from apps.focus.models import FocusItem
from apps.sports.models import SportsLink


def home(request):
    """Home page: latest historical event, focus preview, movie of the day, sports."""
    # Get greeting based on time of day
    hour = datetime.now().hour
    if hour < 12:
        greeting = "Morning"
    elif hour < 17:
        greeting = "Afternoon"
    else:
        greeting = "Evening"

    # Get all historical events ordered for navigation (newest year first)
    events = HistoricalEvent.objects.all()
    total_events = events.count()

    # Get current event index from query param, default to latest (0)
    try:
        current_index = int(request.GET.get('event_index', 0))
    except ValueError:
        current_index = 0

    # Clamp index
    if current_index < 0:
        current_index = 0
    if total_events > 0 and current_index >= total_events:
        current_index = total_events - 1

    current_event = events[current_index] if total_events > 0 else None
    prev_index = current_index + 1 if current_index < total_events - 1 else None
    next_index = current_index - 1 if current_index > 0 else None

    # Focus Today preview (latest 3 pending items)
    focus_items = FocusItem.objects.filter(status='pending')[:3]

    # Sports shortcuts (latest 4)
    sports_links = SportsLink.objects.all()[:4]

    context = {
        'greeting': greeting,
        'current_event': current_event,
        'current_index': current_index,
        'total_events': total_events,
        'prev_index': prev_index,
        'next_index': next_index,
        'focus_items': focus_items,
        'sports_links': sports_links,
        'active_page': 'home',
    }
    return render(request, 'home.html', context)
