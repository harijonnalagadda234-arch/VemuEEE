from django.conf import settings
from django.db import models


class FacultyProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="faculty_profile"
    )

    employee_id = models.CharField(
        max_length=40,
        unique=True
    )

    designation = models.CharField(
        max_length=100,
        blank=True
    )

    qualification = models.CharField(
        max_length=200,
        blank=True
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    def __str__(self):
        return f"{self.employee_id} - {self.user.get_full_name()}"