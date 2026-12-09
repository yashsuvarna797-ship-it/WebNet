from django.urls import path
from . import views

urlpatterns = [
    path("<uuid:uuid>/", views.endpoint_view, name="endpoint_view"),
    path("<uuid:uuid>/<int:pk>", views.EventDetailView.as_view(), name="event_detail"),

]
