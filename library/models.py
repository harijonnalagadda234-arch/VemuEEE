from django.conf import settings
from django.db import models

from students.models import StudentProfile


class Book(models.Model):

    title = models.CharField(max_length=200)

    author = models.CharField(max_length=200)

    isbn = models.CharField(
        max_length=50,
        blank=True
    )

    category = models.CharField(
        max_length=100,
        blank=True
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    available_quantity = models.PositiveIntegerField(
        default=1
    )

    added_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title


class BookIssue(models.Model):

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name="issues"
    )

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE,
        related_name="book_issues"
    )

    issued_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    issue_date = models.DateField(
        auto_now_add=True
    )

    due_date = models.DateField()

    returned = models.BooleanField(
        default=False
    )

    return_date = models.DateField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.book.title} - {self.student}"