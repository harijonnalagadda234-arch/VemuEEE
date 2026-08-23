from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path


urlpatterns = [

    # =====================================================
    # HOME / DASHBOARD
    # =====================================================

    path(
        "",
        include("dashboard_urls")
    ),


    # =====================================================
    # ADMIN
    # =====================================================

    path(
        "admin/",
        admin.site.urls
    ),


    # =====================================================
    # ACCOUNTS
    # =====================================================

    path(
        "accounts/",
        include("accounts.urls")
    ),


    # =====================================================
    # ATTENDANCE
    # =====================================================

    path(
        "attendance/",
        include("attendance.urls")
    ),


    # =====================================================
    # STUDENTS
    # =====================================================

    path(
        "students/",
        include("students.urls")
    ),


    # =====================================================
    # MARKS
    # =====================================================

    path(
        "marks/",
        include("marks.urls")
    ),


    # =====================================================
    # ASSIGNMENTS
    # =====================================================

    path(
        "assignments/",
        include("assignments.urls")
    ),


    # =====================================================
    # LIBRARY
    # =====================================================

    path(
        "library/",
        include("library.urls")
    ),


    # =====================================================
    # TIMETABLE
    # =====================================================

    path(
        "timetable/",
        include("timetable.urls")
    ),


    # =====================================================
    # EVENTS
    # =====================================================

    path(
        "events/",
        include("events.urls")
    ),


    # =====================================================
    # NOTIFICATIONS
    # =====================================================

    path(
        "notifications/",
        include("notifications.urls")
    ),

]


# =========================================================
# MEDIA FILES
# =========================================================

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )