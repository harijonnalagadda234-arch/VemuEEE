from django.conf import settings
from django.db import models


class StudentProfile(models.Model):

    YEAR_CHOICES = [
        (1, "1st Year"),
        (2, "2nd Year"),
        (3, "3rd Year"),
        (4, "4th Year"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="student_profile"
    )

    roll_number = models.CharField(
        max_length=30,
        unique=True
    )

    year = models.PositiveSmallIntegerField(
        choices=YEAR_CHOICES
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    date_of_birth = models.DateField(
        blank=True,
        null=True
    )

    address = models.TextField(
        blank=True
    )

    parent_name = models.CharField(
        max_length=150,
        blank=True
    )

    parent_phone = models.CharField(
        max_length=15,
        blank=True
    )

    admission_year = models.PositiveSmallIntegerField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.roll_number} - {self.user.get_full_name()}"