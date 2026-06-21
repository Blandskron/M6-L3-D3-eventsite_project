from django.db import models
from django.core.exceptions import ValidationError
from django.urls import reverse


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    location = models.CharField(max_length=200)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('date', 'title')
        verbose_name = 'evento'
        verbose_name_plural = 'eventos'

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()
        if self.is_featured and len(self.description.strip()) < 20:
            raise ValidationError({
                'description': 'Un evento destacado requiere al menos 20 caracteres.',
            })

    def get_absolute_url(self):
        return reverse('events:detail', kwargs={'pk': self.pk})
