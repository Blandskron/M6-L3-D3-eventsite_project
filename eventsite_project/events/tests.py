from datetime import date

from django.contrib.admin.sites import site
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Event


class EventModelTests(TestCase):
    def setUp(self):
        self.event = Event.objects.create(
            title='Charla Django',
            description='Introducción al desarrollo web con Django.',
            date=date(2026, 7, 10),
            location='Santiago',
            is_featured=True,
        )

    def test_string_and_absolute_url(self):
        self.assertEqual(str(self.event), 'Charla Django')
        self.assertEqual(
            self.event.get_absolute_url(),
            reverse('events:detail', kwargs={'pk': self.event.pk}),
        )

    def test_event_is_registered_in_admin(self):
        self.assertIn(Event, site._registry)

    def test_featured_event_requires_a_useful_description(self):
        self.event.description = 'Muy breve'
        with self.assertRaisesMessage(ValidationError, 'al menos 20 caracteres'):
            self.event.full_clean()


class EventViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.featured = Event.objects.create(
            title='Conferencia Python',
            description='Una conferencia destacada.',
            date=date(2026, 8, 1),
            location='Valparaíso',
            is_featured=True,
        )
        cls.regular = Event.objects.create(
            title='Taller de APIs',
            description='Taller práctico.',
            date=date(2026, 8, 2),
            location='Concepción',
        )

    def test_home_renders_dynamic_context_and_partials(self):
        response = self.client.get(reverse('events:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'events/home.html')
        self.assertTemplateUsed(response, 'events/base.html')
        self.assertTemplateUsed(response, 'events/partials/navbar.html')
        self.assertContains(response, self.featured.title)
        self.assertContains(response, self.regular.title)
        self.assertEqual(response.context['event_count'], 2)
        self.assertQuerySetEqual(response.context['featured_events'], [self.featured])

    def test_home_empty_state(self):
        Event.objects.all().delete()
        response = self.client.get(reverse('events:home'))
        self.assertContains(response, 'No hay eventos disponibles.')
        self.assertContains(response, 'No hay eventos destacados por ahora.')

    def test_detail_and_missing_detail(self):
        response = self.client.get(self.featured.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.featured.description)

        missing = self.client.get(reverse('events:detail', kwargs={'pk': 9999}))
        self.assertEqual(missing.status_code, 404)

    def test_about_page(self):
        response = self.client.get(reverse('events:about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Acerca del portal')

    def test_unknown_url_returns_custom_404(self):
        response = self.client.get('/ruta-inexistente/')
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, 'events/404.html')
        self.assertContains(response, 'Página no encontrada', status_code=404)
