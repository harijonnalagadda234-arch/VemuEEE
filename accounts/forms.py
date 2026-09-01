from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    UserCreationForm,
)

from .models import User


# =====================================================
# STUDENT LOGIN
# =====================================================

class StudentLoginForm(AuthenticationForm):

    username = forms.CharField(
        label="Student ID",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Student ID",
            }
        ),
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Password",
            }
        ),
    )


# =====================================================
# FACULTY LOGIN
# =====================================================

class FacultyLoginForm(AuthenticationForm):

    username = forms.CharField(
        label="Faculty Username",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Faculty Username",
            }
        ),
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Password",
            }
        ),
    )


# =====================================================
# ADMIN LOGIN
# =====================================================

class AdminLoginForm(AuthenticationForm):

    username = forms.CharField(
        label="Admin Username",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Admin Username",
            }
        ),
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Password",
            }
        ),
    )


# =====================================================
# STUDENT REGISTRATION
# =====================================================

class StudentRegistrationForm(UserCreationForm):

    class Meta:

        model = User

        fields = [
            "username",
            "college_email",
            "first_name",
            "last_name",
            "profile_photo",
            "password1",
            "password2",
        ]

    def save(self, commit=True):

        user = super().save(commit=False)

        user.role = User.Role.STUDENT
        user.is_approved = False

        if commit:
            user.save()

        return user