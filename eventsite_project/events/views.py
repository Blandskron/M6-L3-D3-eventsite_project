from django.shortcuts import render, get_object_or_404
from .models import Event

# Página principal dinámica
def home(request):
    events = Event.objects.all().order_by('-date')
    featured_events = Event.objects.filter(is_featured=True)

    context = {
        'events': events,
        'featured_events': featured_events,
    }

    return render(request, 'events/home.html', context)


# Vista detalle con manejo de error
def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'events/detail.html', {'event': event})


# Página estática
def about(request):
    return render(request, 'events/about.html')