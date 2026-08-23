from django.contrib import admin

from .models import Subject


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):

    list_display = (
        "code",
        "name",
        "year",
    )

    list_filter = (
        "year",
    )

    search_fields = (
        "code",
        "name",
    )

    filter_horizontal = (
        "faculty",
    )