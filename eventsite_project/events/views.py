from django.shortcuts import render
from django.views.generic import DetailView, ListView, TemplateView

from .models import Event


class HomeView(ListView):
    """Vista basada en clase con contenido dinámico y contexto adicional."""

    model = Event
    template_name = 'events/home.html'
    context_object_name = 'events'

    def get_queryset(self):
        return Event.objects.all().order_by('date', 'title')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_events'] = context['events'].filter(is_featured=True)
        context['event_count'] = context['events'].count()
        return context


class EventDetailView(DetailView):
    model = Event
    template_name = 'events/detail.html'
    context_object_name = 'event'


class AboutView(TemplateView):
    template_name = 'events/about.html'


def error_404(request, exception):
    return render(request, 'events/404.html', status=404)


def error_500(request):
    return render(request, 'events/500.html', status=500)
