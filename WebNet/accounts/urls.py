from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("login/", views.AppLoginView.as_view(), name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("signup/", views.signup_view, name="signup"),
    path("password change/", views.AppPasswordChangeView.as_view(), name="password_change"),
    path("password change done/", views.AppPasswordChangeDoneView.as_view(), name="password_change_done"),
    path("password reset/", views.AppPasswordResetView.as_view(), name="password_reset"),
    path("password reset done/", views.AppPasswordResetDoneView.as_view(), name="password_reset_done"),
    path("password reset confirm/<uidb64>/<token>/", views.AppPasswordResetConfirmView.as_view(), name="password_reset_confirm"),

]