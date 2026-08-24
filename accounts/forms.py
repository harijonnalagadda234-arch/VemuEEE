from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.forms import UserCreationForm

from .models import User


class StudentLoginForm(forms.Form):

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Enter username",
            "autocomplete": "username",
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Enter password",
            "autocomplete": "current-password",
        })
    )

    def clean(self):

        cleaned_data = super().clean()

        username = cleaned_data.get("username")
        password = cleaned_data.get("password")

        if username and password:

            user = authenticate(
                username=username,
                password=password,
            )

            if user is None:
                raise forms.ValidationError(
                    "Invalid username or password."
                )

            if not user.is_active:
                raise forms.ValidationError(
                    "This account is inactive."
                )

            self.user_cache = user

        return cleaned_data

    def get_user(self):
        return getattr(self, "user_cache", None)


class FacultyLoginForm(StudentLoginForm):
    pass


class AdminLoginForm(StudentLoginForm):
    pass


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


# =====================================================
# FACULTY REGISTRATION
# =====================================================

class FacultyRegistrationForm(UserCreationForm):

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

        user.role = User.Role.FACULTY
        user.is_approved = False

        if commit:
            user.save()

        return user


# =====================================================
# REGISTER ALIAS
# =====================================================

class RegisterForm(StudentRegistrationForm):
    pass