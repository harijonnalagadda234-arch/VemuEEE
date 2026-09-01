from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from attendance.models import Attendance
from marks.models import Mark

from .models import StudentProfile


@login_required
def my_attendance(request):

    if request.user.role != "STUDENT":
        messages.error(
            request,
            "Only students can view attendance."
        )
        return redirect("dashboard")

    try:
        student = StudentProfile.objects.get(
            user=request.user
        )
    except StudentProfile.DoesNotExist:
        messages.error(
            request,
            "Student profile not found. Please contact admin."
        )
        return redirect("dashboard")

    records = Attendance.objects.filter(
        student=student
    ).select_related(
        "subject"
    ).order_by(
        "-date",
        "period_number"
    )

    return render(
        request,
        "students/my_attendance.html",
        {
            "student": student,
            "records": records,
        }
    )


@login_required
def student_marks(request):

    if request.user.role != "STUDENT":
        messages.error(
            request,
            "Only students can view marks."
        )
        return redirect("dashboard")

    try:
        student = StudentProfile.objects.get(
            user=request.user
        )
    except StudentProfile.DoesNotExist:
        messages.error(
            request,
            "Student profile not found. Please contact admin."
        )
        return redirect("dashboard")

    marks = Mark.objects.filter(
        student=student
    ).select_related(
        "subject"
    ).order_by(
        "subject__name",
        "component"
    )

    return render(
        request,
        "students/student_marks.html",
        {
            "student": student,
            "marks": marks,
        }
    )