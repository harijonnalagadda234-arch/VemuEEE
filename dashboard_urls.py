from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import render
from django.urls import path

from attendance.models import Attendance
from marks.models import Mark
from assignments.models import Assignment, AssignmentSubmission
from library.models import BookIssue
from students.models import StudentProfile


# =========================================================
# DASHBOARD
# =========================================================

@login_required
def dashboard(request):

    context = {}

    # =====================================================
    # STUDENT
    # =====================================================

    if request.user.role == "STUDENT":

        try:

            student = StudentProfile.objects.get(
                user=request.user
            )

        except StudentProfile.DoesNotExist:

            student = None


        if student:

            # =============================================
            # ATTENDANCE
            # =============================================

            attendance = Attendance.objects.filter(
                student=student
            )

            total_attendance = attendance.count()

            present_count = attendance.filter(
                present=True
            ).count()

            absent_count = attendance.filter(
                present=False
            ).count()


            if total_attendance > 0:

                attendance_percentage = round(
                    (present_count / total_attendance) * 100,
                    2
                )

            else:

                attendance_percentage = 0


            # =============================================
            # MARKS
            # =============================================

            average = Mark.objects.filter(
                student=student
            ).aggregate(
                average=Avg("marks")
            )["average"]


            if average is None:

                average_marks = 0

            else:

                average_marks = round(
                    float(average),
                    2
                )


            # =============================================
            # ASSIGNMENTS
            # =============================================

            assignments = Assignment.objects.filter(
                year=student.year
            )

            assignment_count = assignments.count()


            submitted_count = AssignmentSubmission.objects.filter(
                student=student,
                assignment__in=assignments
            ).count()


            pending_count = max(
                assignment_count - submitted_count,
                0
            )


            # =============================================
            # LIBRARY
            # =============================================

            issued_books = BookIssue.objects.filter(
                student=student,
                returned=False
            ).count()


            # =============================================
            # STUDENT CONTEXT
            # =============================================

            context = {

                "present_count": present_count,

                "absent_count": absent_count,

                "total_attendance": total_attendance,

                "attendance_percentage":
                    attendance_percentage,

                "average_marks":
                    average_marks,

                "assignment_count":
                    assignment_count,

                "submitted_count":
                    submitted_count,

                "pending_count":
                    pending_count,

                "issued_books":
                    issued_books,

            }


    # =====================================================
    # FACULTY
    # =====================================================

    elif request.user.role == "FACULTY":

        context = {

            "attendance_count":
                Attendance.objects.filter(
                    marked_by=request.user
                ).count(),

            "marks_count":
                Mark.objects.filter(
                    subject__faculty=request.user
                ).count(),

            "assignment_count":
                Assignment.objects.filter(
                    created_by=request.user
                ).count(),

            "issued_books":
                BookIssue.objects.filter(
                    issued_by=request.user,
                    returned=False
                ).count(),

        }


    # =====================================================
    # ADMIN
    # =====================================================

    elif request.user.role == "ADMIN":

        context = {

            "attendance_count":
                Attendance.objects.count(),

            "marks_count":
                Mark.objects.count(),

            "assignment_count":
                Assignment.objects.count(),

            "issued_books":
                BookIssue.objects.filter(
                    returned=False
                ).count(),

        }


    # =====================================================
    # RENDER
    # =====================================================

    return render(
        request,
        "dashboard/home.html",
        context
    )


# =========================================================
# URLS
# =========================================================

urlpatterns = [

    path(
        "",
        dashboard,
        name="dashboard"
    ),

]