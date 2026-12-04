from django.contrib.auth import forms as auth_forms
from django import forms
from django.contrib.auth.models import User

class SignUpForm(auth_forms.UserCreationForm):
    email = forms.EmailField(max_length=100)
    class Meta:
        model = User
        fields = ['username','email']

