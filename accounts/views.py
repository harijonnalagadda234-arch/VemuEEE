from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import (
    StudentLoginForm,
    FacultyLoginForm,
    AdminLoginForm,
    StudentRegistrationForm,
)


class StudentLoginView(LoginView):

    template_name = "accounts/student_login.html"
    authentication_form = StudentLoginForm

    def form_valid(self, form):

        user = form.get_user()

        if user.role != User.Role.STUDENT:
            messages.error(
                self.request,
                "This account is not a student account."
            )
            return redirect("student_login")

        if not user.is_approved:
            messages.error(
                self.request,
                "Your student account is waiting for approval."
            )
            return redirect("student_login")

        login(self.request, user)

        return redirect("/")


class FacultyLoginView(LoginView):

    template_name = "accounts/faculty_login.html"
    authentication_form = FacultyLoginForm

    def form_valid(self, form):

        user = form.get_user()

        if user.role != User.Role.FACULTY:
            messages.error(
                self.request,
                "This account is not a faculty account."
            )
            return redirect("faculty_login")

        if not user.is_approved:
            messages.error(
                self.request,
                "Your faculty account is waiting for approval."
            )
            return redirect("faculty_login")

        login(self.request, user)

        return redirect("/")


class AdminLoginView(LoginView):

    template_name = "accounts/admin_login.html"
    authentication_form = AdminLoginForm

    def form_valid(self, form):

        user = form.get_user()

        if not user.is_staff:
            messages.error(
                self.request,
                "You do not have administrator permission."
            )
            return redirect("admin_login")

        login(self.request, user)

        return redirect("/admin/")


def register(request):

    if request.method == "POST":

        form = StudentRegistrationForm(request.POST, request.FILES)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Registration successful. Please wait for approval."
            )

            return redirect("student_login")

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )