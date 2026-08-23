from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from .forms import BookForm, BookIssueForm
from .models import Book, BookIssue


@login_required
def book_list(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to manage the library."
        )

        return redirect("dashboard")

    books = Book.objects.all().order_by(
        "title"
    )

    return render(
        request,
        "library/book_list.html",
        {
            "books": books,
        }
    )


@login_required
def add_book(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to add books."
        )

        return redirect("dashboard")

    if request.method == "POST":

        form = BookForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Book added successfully."
            )

            return redirect(
                "book_list"
            )

    else:

        form = BookForm()

    return render(
        request,
        "library/add_book.html",
        {
            "form": form,
        }
    )


@login_required
def issue_book(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to issue books."
        )

        return redirect("dashboard")

    if request.method == "POST":

        form = BookIssueForm(
            request.POST
        )

        if form.is_valid():

            issue = form.save(
                commit=False
            )

            book = issue.book

            if book.available_quantity <= 0:

                messages.error(
                    request,
                    "This book is not available."
                )

                return render(
                    request,
                    "library/issue_book.html",
                    {
                        "form": form,
                    }
                )

            issue.issued_by = request.user

            issue.save()

            book.available_quantity -= 1

            book.save(
                update_fields=[
                    "available_quantity"
                ]
            )

            messages.success(
                request,
                "Book issued successfully."
            )

            return redirect(
                "book_list"
            )

    else:

        form = BookIssueForm()

    return render(
        request,
        "library/issue_book.html",
        {
            "form": form,
        }
    )


@login_required
def return_book(request, issue_id):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to return books."
        )

        return redirect("dashboard")

    issue = get_object_or_404(
        BookIssue,
        id=issue_id
    )

    if not issue.returned:

        issue.returned = True

        issue.return_date = date.today()

        issue.save(
            update_fields=[
                "returned",
                "return_date",
            ]
        )

        book = issue.book

        book.available_quantity += 1

        if book.available_quantity > book.quantity:

            book.available_quantity = book.quantity

        book.save(
            update_fields=[
                "available_quantity"
            ]
        )

        messages.success(
            request,
            "Book returned successfully."
        )

    return redirect(
        "book_issues"
    )


@login_required
def book_issues(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to view book issues."
        )

        return redirect("dashboard")

    issues = BookIssue.objects.select_related(
        "book",
        "student",
        "student__user",
    ).order_by(
        "-issue_date"
    )

    return render(
        request,
        "library/book_issues.html",
        {
            "issues": issues,
        }
    )


@login_required
def my_library(request):

    if request.user.role != "STUDENT":

        messages.error(
            request,
            "Only students can view their library."
        )

        return redirect("dashboard")

    from students.models import StudentProfile

    try:

        student = StudentProfile.objects.get(
            user=request.user
        )

    except StudentProfile.DoesNotExist:

        messages.error(
            request,
            "Student profile not found."
        )

        return redirect("dashboard")

    issues = BookIssue.objects.filter(
        student=student
    ).select_related(
        "book"
    ).order_by(
        "-issue_date"
    )

    return render(
        request,
        "library/my_library.html",
        {
            "issues": issues,
        }
    )