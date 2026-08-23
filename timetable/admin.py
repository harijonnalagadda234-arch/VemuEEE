from django.contrib import admin

from .models import Timetable


@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):

    list_display = (
        "year",
        "subject",
        "day",
        "start_time",
        "end_time",
        "room",
        "faculty_name",
    )

    list_filter = (
        "year",
        "day",
        "subject",
    )

    search_fields = (
        "subject__name",
        "faculty_name",
        "room",
    )

    ordering = (
        "year",
        "day",
        "start_time",
    )