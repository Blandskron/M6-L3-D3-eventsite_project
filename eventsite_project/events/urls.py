from django.urls import path
from . import views

app_name = "events"

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('event/<int:pk>/', views.EventDetailView.as_view(), name='detail'),
]
