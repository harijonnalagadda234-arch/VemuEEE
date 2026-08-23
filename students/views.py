from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from attendance.models import Attendance
from marks.models import Mark

from .models import StudentProfile


@login_required
def my_attendance(request):

    student = StudentProfile.objects.get(
        user=request.user
    )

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

    student = StudentProfile.objects.get(
        user=request.user
    )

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