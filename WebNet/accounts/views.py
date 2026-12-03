from django.shortcuts import render, redirect
from django.contrib.auth import views as auth_views
from . import forms
from django.contrib.auth import login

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


# Create your views here.
