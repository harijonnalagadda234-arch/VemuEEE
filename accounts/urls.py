from django.contrib.auth.views import LogoutView
from django.urls import path

from .views import (
    StudentLoginView,
    FacultyLoginView,
    AdminLoginView,
    register,
)


urlpatterns = [

    # =====================================================
    # STUDENT LOGIN
    # =====================================================

    path(
        "student-login/",
        StudentLoginView.as_view(),
        name="student_login",
    ),


    # =====================================================
    # FACULTY LOGIN
    # =====================================================

    path(
        "faculty-login/",
        FacultyLoginView.as_view(),
        name="faculty_login",
    ),


    # =====================================================
    # ADMIN LOGIN
    # =====================================================

    path(
        "admin-login/",
        AdminLoginView.as_view(),
        name="admin_login",
    ),


    # =====================================================
    # REGISTRATION
    # =====================================================

    path(
        "register/",
        register,
        name="register",
    ),


    # =====================================================
    # LOGOUT
    # =====================================================

    path(
        "logout/",
        LogoutView.as_view(),
        name="logout",
    ),

]