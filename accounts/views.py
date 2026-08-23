from django.contrib.auth.views import LoginView
from django.shortcuts import render

from .forms import (
    StudentRegistrationForm,
    FacultyRegistrationForm,
)


# =========================================================
# STUDENT LOGIN
# =========================================================

class StudentLoginView(LoginView):

    template_name = "accounts/student_login.html"

    def form_valid(self, form):

        user = form.get_user()

        # Check Student role
        if user.role != "STUDENT":

            form.add_error(
                None,
                "This is not a Student account."
            )

            return self.form_invalid(form)

        # Check Admin approval
        if not user.is_approved:

            form.add_error(
                None,
                "Your account is not approved by Admin yet."
            )

            return self.form_invalid(form)

        # Login
        return super().form_valid(form)


# =========================================================
# FACULTY LOGIN
# =========================================================

class FacultyLoginView(LoginView):

    template_name = "accounts/faculty_login.html"

    def form_valid(self, form):

        user = form.get_user()

        # Check Faculty role
        if user.role != "FACULTY":

            form.add_error(
                None,
                "This is not a Faculty account."
            )

            return self.form_invalid(form)

        # Check Admin approval
        if not user.is_approved:

            form.add_error(
                None,
                "Your account is not approved by Admin yet."
            )

            return self.form_invalid(form)

        # Login
        return super().form_valid(form)


# =========================================================
# ADMIN LOGIN
# =========================================================

class AdminLoginView(LoginView):

    template_name = "accounts/admin_login.html"

    def form_valid(self, form):

        user = form.get_user()

        # Check Admin role
        if user.role != "ADMIN":

            form.add_error(
                None,
                "This is not an Admin account."
            )

            return self.form_invalid(form)

        # Admin login
        return super().form_valid(form)


# =========================================================
# REGISTRATION
# =========================================================

def register(request):

    # =====================================================
    # GET ROLE
    #
    # Student:
    # /accounts/register/?role=student
    #
    # Faculty:
    # /accounts/register/?role=faculty
    # =====================================================

    role = request.GET.get(
        "role",
        "student"
    ).lower()


    # =====================================================
    # SELECT REGISTRATION FORM
    # =====================================================

    if role == "faculty":

        form_class = FacultyRegistrationForm

    else:

        role = "student"

        form_class = StudentRegistrationForm


    # =====================================================
    # POST
    # =====================================================

    if request.method == "POST":

        form = form_class(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            user = form.save()

            return render(
                request,
                "accounts/registration_success.html",
                {
                    "user": user,
                    "role": role,
                }
            )


    # =====================================================
    # GET
    # =====================================================

    else:

        form = form_class()


    # =====================================================
    # REGISTER PAGE
    # =====================================================

    return render(
        request,
        "accounts/register.html",
        {
            "form": form,
            "role": role,
        }
    )