from django.contrib import admin

from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        "date",
        "period_number",
        "subject",
        "student",
        "present",
        "marked_by",
    )

    list_filter = (
        "date",
        "period_number",
        "subject",
        "present",
    )

    search_fields = (
        "student__roll_number",
        "student__user__first_name",
        "student__user__last_name",
        "subject__name",
        "subject__code",
    )

    list_editable = (
        "present",
    )

    ordering = (
        "-date",
        "period_number",
    )