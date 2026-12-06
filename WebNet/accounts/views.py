from django.shortcuts import render, redirect
from django.contrib.auth import views as auth_views
from . import forms
from django.contrib.auth import login, logout
from django.urls import reverse_lazy 
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin



class AppLoginView(auth_views.LoginView):
    template_name = "accounts/login.html"

@login_required
def logout_view(request):
    logout(request)
    return redirect('dashboard:home')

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


class AppPasswordChangeView(auth_views.PasswordChangeView, LoginRequiredMixin):
    template_name = "accounts/password_change/password_change.html"

class AppPasswordChangeDoneView(auth_views.PasswordChangeDoneView, LoginRequiredMixin):
    template_name = "accounts/password_change/password_change_done.html"

class AppPasswordResetView(auth_views.PasswordResetView, LoginRequiredMixin):
    template_name = "accounts/password_reset/password_reset.html"
    
class AppPasswordResetDoneView(auth_views.PasswordResetDoneView, LoginRequiredMixin):
    template_name = "accounts/password_reset/password_reset_done.html"

class AppPasswordResetConfirmView(auth_views.PasswordResetConfirmView, LoginRequiredMixin):
    template_name = "accounts/password_reset/password_reset_confirm.html"
    success_url = reverse_lazy('login')


# Create your views here.
