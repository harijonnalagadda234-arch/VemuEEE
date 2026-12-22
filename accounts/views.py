from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import (
    StudentLoginForm,
    FacultyLoginForm,
    AdminLoginForm,
    StudentRegistrationForm,
)


# =========================================================
# STUDENT LOGIN
# =========================================================

class CampusSyncLoginView(LoginView):

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["login_form"] = context["form"]
        if context["current_portal"] == "student":
            context["registration_form"] = StudentRegistrationForm(
                auto_id="registration_%s"
            )
        return context


class StudentLoginView(CampusSyncLoginView):

    template_name = "accounts/student_login.html"

    authentication_form = StudentLoginForm

    redirect_authenticated_user = False

    extra_context = {"current_portal": "student"}

    def form_valid(self, form):

        user = form.get_user()

        # Check student role
        if user.role != "STUDENT":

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

        # Login user
        login(
            self.request,
            user
        )

        # Open dashboard
        return redirect("dashboard")


# =========================================================
# FACULTY LOGIN
# =========================================================

class FacultyLoginView(CampusSyncLoginView):

    template_name = "accounts/faculty_login.html"

    authentication_form = FacultyLoginForm

    redirect_authenticated_user = False

    extra_context = {"current_portal": "faculty"}

    def form_valid(self, form):

        user = form.get_user()

        # Check faculty role
        if user.role != "FACULTY":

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

        # Login user
        login(
            self.request,
            user
        )

        # Open dashboard
        return redirect("dashboard")


# =========================================================
# ADMIN LOGIN
# =========================================================

class AdminLoginView(CampusSyncLoginView):

    template_name = "accounts/admin_login.html"

    authentication_form = AdminLoginForm

    redirect_authenticated_user = False

    extra_context = {"current_portal": "admin"}

    def form_valid(self, form):

        user = form.get_user()

        # Check admin role
        if user.role != "ADMIN":

            messages.error(
                self.request,
                "This account is not an administrator account."
            )

            return redirect("admin_login")

        # Check staff permission
        if not user.is_staff:

            messages.error(
                self.request,
                "You do not have administrator permission."
            )

            return redirect("admin_login")

        # Login user
        login(
            self.request,
            user
        )

        # Open Django admin
        return redirect("/admin/")


# =========================================================
# REGISTER STUDENT
# =========================================================

def register(request):

    if request.method == "POST":

        form = StudentRegistrationForm(
            request.POST,
            request.FILES,
            auto_id="registration_%s",
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Registration successful. Please wait for approval."
            )

            return redirect("student_login")

    else:

        form = StudentRegistrationForm(auto_id="registration_%s")

    return render(
        request,
        "accounts/register.html",
        {
            "auth_mode": "register",
            "current_portal": "student",
            "login_form": StudentLoginForm(request=request),
            "registration_form": form,
        }
    )
