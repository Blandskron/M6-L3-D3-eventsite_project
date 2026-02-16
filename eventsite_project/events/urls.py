from django.urls import path
from . import views

app_name = "events"

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('event/<int:event_id>/', views.event_detail, name='detail'),
]