from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import (
    StudentLoginForm,
    FacultyLoginForm,
    AdminLoginForm,
    RegisterForm,
)


# =========================================================
# STUDENT LOGIN
# =========================================================

class StudentLoginView(LoginView):

    template_name = "accounts/student_login.html"

    authentication_form = StudentLoginForm

    def form_valid(self, form):

        user = form.get_user()

        # Check student role
        if user.role != user.Role.STUDENT:

            messages.error(
                self.request,
                "This account is not a student account."
            )

            return redirect("student_login")

        # Check approval
        if not user.is_approved:

            messages.error(
                self.request,
                "Your student account is waiting for approval."
            )

            return redirect("student_login")

        # Login
        login(self.request, user)

        return redirect("/")


# =========================================================
# FACULTY LOGIN
# =========================================================

class FacultyLoginView(LoginView):

    template_name = "accounts/faculty_login.html"

    authentication_form = FacultyLoginForm

    def form_valid(self, form):

        user = form.get_user()

        # Check faculty role
        if user.role != user.Role.FACULTY:

            messages.error(
                self.request,
                "This account is not a faculty account."
            )

            return redirect("faculty_login")

        # Check approval
        if not user.is_approved:

            messages.error(
                self.request,
                "Your faculty account is waiting for approval."
            )

            return redirect("faculty_login")

        # Login
        login(self.request, user)

        return redirect("/")


# =========================================================
# ADMIN LOGIN
# =========================================================

class AdminLoginView(LoginView):

    template_name = "accounts/admin_login.html"

    authentication_form = AdminLoginForm

    def form_valid(self, form):

        user = form.get_user()

        # Check admin permission
        if not user.is_staff:

            messages.error(
                self.request,
                "You do not have administrator permission."
            )

            return redirect("admin_login")

        # Login
        login(self.request, user)

        # Django admin
        return redirect("/admin/")


# =========================================================
# REGISTER
# =========================================================

def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Registration successful. Your account is waiting for approval."
            )

            return redirect("student_login")

    else:

        form = RegisterForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form,
        }
    )