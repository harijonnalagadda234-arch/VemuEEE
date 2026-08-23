from django.conf import settings
from django.db import models


class Event(models.Model):

    EVENT_TYPES = [
        ("FUNCTION", "Function"),
        ("SEMINAR", "Seminar"),
        ("WORKSHOP", "Workshop"),
        ("OTHER", "Other"),
    ]

    title = models.CharField(
        max_length=200
    )

    event_type = models.CharField(
        max_length=20,
        choices=EVENT_TYPES,
        default="OTHER"
    )

    description = models.TextField(
        blank=True
    )

    event_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField(
        blank=True,
        null=True
    )

    venue = models.CharField(
        max_length=200
    )

    organizer = models.CharField(
        max_length=200,
        blank=True
    )

    image = models.ImageField(
        upload_to="events/",
        blank=True,
        null=True
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = [
            "event_date",
            "start_time",
        ]

    def __str__(self):
        return self.title