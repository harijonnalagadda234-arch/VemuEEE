from django import forms
from django.contrib.auth import authenticate

from .models import User


class StudentLoginForm(forms.Form):

    username = forms.CharField(
        label="Username",
        max_length=150
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput
    )

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user_cache = None
        super().__init__(*args, **kwargs)

    def clean(self):

        cleaned_data = super().clean()

        username = cleaned_data.get("username")
        password = cleaned_data.get("password")

        if username and password:

            self.user_cache = authenticate(
                self.request,
                username=username,
                password=password
            )

            if self.user_cache is None:

                raise forms.ValidationError(
                    "Invalid username or password."
                )

        return cleaned_data

    def get_user(self):
        return self.user_cache


class FacultyLoginForm(forms.Form):

    username = forms.CharField(
        label="Username",
        max_length=150
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput
    )

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user_cache = None
        super().__init__(*args, **kwargs)

    def clean(self):

        cleaned_data = super().clean()

        username = cleaned_data.get("username")
        password = cleaned_data.get("password")

        if username and password:

            self.user_cache = authenticate(
                self.request,
                username=username,
                password=password
            )

            if self.user_cache is None:

                raise forms.ValidationError(
                    "Invalid username or password."
                )

        return cleaned_data

    def get_user(self):
        return self.user_cache


class AdminLoginForm(forms.Form):

    username = forms.CharField(
        label="Username",
        max_length=150
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput
    )

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user_cache = None
        super().__init__(*args, **kwargs)

    def clean(self):

        cleaned_data = super().clean()

        username = cleaned_data.get("username")
        password = cleaned_data.get("password")

        if username and password:

            self.user_cache = authenticate(
                self.request,
                username=username,
                password=password
            )

            if self.user_cache is None:

                raise forms.ValidationError(
                    "Invalid username or password."
                )

        return cleaned_data


    def get_user(self):
        return self.user_cache


class StudentRegistrationForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    password_confirm = forms.CharField(
        widget=forms.PasswordInput
    )

    class Meta:

        model = User

        fields = [
            "username",
            "college_email",
            "password",
        ]

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get(
            "password_confirm"
        )

        if password and password_confirm:

            if password != password_confirm:

                raise forms.ValidationError(
                    "Passwords do not match."
                )

        return cleaned_data

    def save(self, commit=True):

        user = super().save(commit=False)

        user.role = User.Role.STUDENT
        user.is_approved = False
        user.is_active = True

        user.set_password(
            self.cleaned_data["password"]
        )

        if commit:
            user.save()

        return user