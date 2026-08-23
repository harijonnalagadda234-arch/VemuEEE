from django.contrib import admin
from .models import StudentProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = (
        "roll_number",
        "user",
        "year",
        "phone",
        "admission_year",
    )

    list_filter = (
        "year",
        "admission_year",
    )

    search_fields = (
        "roll_number",
        "user__username",
        "user__first_name",
        "user__last_name",
        "user__college_email",
    )