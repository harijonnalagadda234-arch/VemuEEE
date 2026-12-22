from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static

from .views import dashboard


admin.site.site_header = "CampusSync Administration"
admin.site.site_title = "CampusSync Admin"
admin.site.index_title = "CampusSync Management Portal"


urlpatterns = [

    path(
        "admin-login/",
        RedirectView.as_view(
            url="/accounts/admin-login/",
            permanent=False,
        ),
    ),

    # =====================================================
    # DASHBOARD / HOME
    # =====================================================

    path(
        "",
        dashboard,
        name="dashboard",
    ),


    # =====================================================
    # ADMIN
    # =====================================================

    path(
        "admin/",
        admin.site.urls,
    ),


    # =====================================================
    # ACCOUNTS
    # =====================================================

    path(
        "accounts/",
        include("accounts.urls"),
    ),


    # =====================================================
    # STUDENTS
    # =====================================================

    path(
        "students/",
        include("students.urls"),
    ),


    # =====================================================
    # FACULTY
    # =====================================================

    path(
        "faculty/",
        include("faculty.urls"),
    ),


    # =====================================================
    # ACADEMICS
    # =====================================================

    path(
        "academics/",
        include("academics.urls"),
    ),


    # =====================================================
    # ATTENDANCE
    # =====================================================

    path(
        "attendance/",
        include("attendance.urls"),
    ),


    # =====================================================
    # ASSIGNMENTS
    # =====================================================

    path(
        "assignments/",
        include("assignments.urls"),
    ),


    # =====================================================
    # LIBRARY
    # =====================================================

    path(
        "library/",
        include("library.urls"),
    ),


    # =====================================================
    # TIMETABLE
    # =====================================================

    path(
        "timetable/",
        include("timetable.urls"),
    ),


    # =====================================================
    # EVENTS
    # =====================================================

    path(
        "events/",
        include("events.urls"),
    ),


    # =====================================================
    # REPORTS
    # =====================================================

    path(
        "reports/",
        include("reports.urls"),
    ),


    # =====================================================
    # MARKS
    # =====================================================

    path(
        "marks/",
        include("marks.urls"),
    ),


    # =====================================================
    # NOTIFICATIONS
    # =====================================================

    path(
        "notifications/",
        include("notifications.urls"),
    ),
]


# =========================================================
# MEDIA FILES
# =========================================================

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )