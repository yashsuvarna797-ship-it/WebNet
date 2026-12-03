from django.urls import path
from . import views

urlpatterns = [
    path("Home", views.index_view, name="home")
]
