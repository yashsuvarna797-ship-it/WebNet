from django.urls import path
from . import views

urlpatterns = [
    path("Login/", views.AppLoginView.as_view(), name="login"),
    path("Signup/", views.signup_view, name="signup"),
]