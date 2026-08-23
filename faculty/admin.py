from django.contrib import admin
from .models import FacultyProfile


@admin.register(FacultyProfile)
class FacultyProfileAdmin(admin.ModelAdmin):

    list_display = (
        "employee_id",
        "user",
        "designation",
        "qualification",
        "phone",
    )

    list_filter = (
        "designation",
        "qualification",
    )

    search_fields = (
        "employee_id",
        "user__username",
        "user__first_name",
        "user__last_name",
        "user__college_email",
    )