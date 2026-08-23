from django.conf import settings
from django.db import models

from academics.models import Subject
from students.models import StudentProfile


class Attendance(models.Model):

    date = models.DateField()

    period_number = models.PositiveSmallIntegerField()

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="attendance_records"
    )

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE,
        related_name="attendance_records"
    )

    present = models.BooleanField(
        default=False
    )

    marked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="attendance_marked"
    )




    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "date",
                    "period_number",
                    "subject",
                    "student",
                ],
                name="unique_attendance_record"
            )
        ]

        ordering = [
            "-date",
            "period_number",
        ]

    def __str__(self):

        status = "Present" if self.present else "Absent"

        return (
            f"{self.student.roll_number} | "
            f"{self.subject.code} | "
            f"{self.date} | "
            f"Period {self.period_number} | "
            f"{status}"
        )