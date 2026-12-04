from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.AppLoginView.as_view(), name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("password change/", views.AppPasswordChangeView.as_view(), name="password_change"),
    path("password change done/", views.AppPasswordChangeDoneView.as_view(), name="password_change_done"),

]