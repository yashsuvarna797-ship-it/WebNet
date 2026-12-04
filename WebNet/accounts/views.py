from django.shortcuts import render, redirect
from django.contrib.auth import views as auth_views
from . import forms
from django.contrib.auth import login
from django.urls import reverse_lazy 


class AppLoginView(auth_views.LoginView):
    template_name = "accounts/login.html"

def signup_view(request):
    if request.method == "POST":
        form = forms.SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard:home')

    else:
        form = forms.SignUpForm()
    return render(request, "accounts/signup.html", {"form":form})

class AppPasswordChangeView(auth_views.PasswordChangeView):
    template_name = "accounts/password_change/password_change.html"

class AppPasswordChangeDoneView(auth_views.PasswordChangeDoneView):
    template_name = "accounts/password_change/password_change_done.html"

class AppPasswordResetView(auth_views.PasswordResetView):
    template_name = "accounts/password_reset/password_reset.html"
    
class AppPasswordResetDoneView(auth_views.PasswordResetDoneView):
    template_name = "accounts/password_reset/password_reset_done.html"

class AppPasswordResetConfirmView(auth_views.PasswordResetConfirmView):
    template_name = "accounts/password_reset/password_reset_confirm.html"
    success_url = reverse_lazy('login')


# Create your views here.
