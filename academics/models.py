from django.conf import settings
from django.db import models


class Subject(models.Model):

    YEAR_CHOICES = [
        (1, "1st Year"),
        (2, "2nd Year"),
        (3, "3rd Year"),
        (4, "4th Year"),
    ]

    name = models.CharField(
        max_length=150
    )

    code = models.CharField(
        max_length=30,
        unique=True
    )

    year = models.PositiveSmallIntegerField(
        choices=YEAR_CHOICES
    )

    faculty = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name="subjects_taught",
        limit_choices_to={
            "role": "FACULTY"
        }
    )

    def __str__(self):
        return f"{self.code} - {self.name}"