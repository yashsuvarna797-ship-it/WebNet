from django.urls import path
from . import views

urlpatterns = [
    path("Create URL", views.create_url_view, name="create_url"),
    path("Validate URL/<uuid:endpoint_id>", views.validate_url_view, name="validate_url"),

]
