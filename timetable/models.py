from django.db import models

from academics.models import Subject


class Timetable(models.Model):

    DAYS = [
        ("MONDAY", "Monday"),
        ("TUESDAY", "Tuesday"),
        ("WEDNESDAY", "Wednesday"),
        ("THURSDAY", "Thursday"),
        ("FRIDAY", "Friday"),
        ("SATURDAY", "Saturday"),
    ]

    year = models.PositiveSmallIntegerField()

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    day = models.CharField(
        max_length=20,
        choices=DAYS
    )

    start_time = models.TimeField()

    end_time = models.TimeField()

    room = models.CharField(
        max_length=100,
        blank=True
    )

    faculty_name = models.CharField(
        max_length=150,
        blank=True
    )

    class Meta:

        ordering = [
            "year",
            "day",
            "start_time"
        ]

    def __str__(self):

        return (
            f"{self.subject.name} - "
            f"{self.get_day_display()}"
        )