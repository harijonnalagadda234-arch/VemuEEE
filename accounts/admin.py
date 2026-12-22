from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "username",
        "college_email",
        "role",
        "is_approved",
        "is_active",
    )

    list_filter = (
        "role",
        "is_approved",
        "is_active",
    )

    search_fields = (
        "username",
        "college_email",
        "first_name",
        "last_name",
    )

    ordering = ("role", "username")

    list_editable = (
        "is_approved",
        "is_active",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "CampusSync Account Details",
            {
                "fields": (
                    "college_email",
                    "role",
                    "is_approved",
                    "profile_photo",
                )
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "CampusSync Account Details",
            {
                "fields": (
                    "college_email",
                    "role",
                    "is_approved",
                    "profile_photo",
                )
            },
        ),
    )