from django.conf import settings
from django.db import models

from academics.models import Subject
from students.models import StudentProfile


class Assignment(models.Model):

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    year = models.PositiveSmallIntegerField()

    deadline = models.DateTimeField()

    max_marks = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=10
    )

    reference_file = models.FileField(
        upload_to="assignments/reference/",
        blank=True,
        null=True
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )


class AssignmentSubmission(models.Model):

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE
    )

    pdf_file = models.FileField(
        upload_to="assignments/submissions/"
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    marks = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        blank=True,
        null=True
    )

    remarks = models.TextField(
        blank=True
    )


    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "assignment",
                    "student"
                ],
                name="one_submission_per_assignment_student"
            )
        ]


class FacultyAddedAssignment(models.Model):

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=200
    )

    pdf_file = models.FileField(
        upload_to="assignments/faculty_added/"
    )

    added_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )

    added_at = models.DateTimeField(
        auto_now_add=True
    )