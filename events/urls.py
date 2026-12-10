
from django.urls import path
from . import views

urlpatterns = [
    path("events", views.create_event),
    path("events/<str:id>", views.get_event),
    path("stats", views.stats),
]
