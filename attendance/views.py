from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from academics.models import Subject
from students.models import StudentProfile

from .forms import AttendanceFilterForm
from .models import Attendance


# =========================================================
# FACULTY / ADMIN - MARK ATTENDANCE
# =========================================================

@login_required
def mark_attendance(request):

    # Only Faculty and Admin
    if request.user.role not in ["FACULTY", "ADMIN"]:
        messages.error(
            request,
            "You are not allowed to mark attendance."
        )
        return redirect("dashboard")

    # -----------------------------------------------------
    # POST
    # -----------------------------------------------------

    if request.method == "POST":

        action = request.POST.get("action")

        # =================================================
        # LOAD STUDENTS
        # =================================================

        if action == "load":

            form = AttendanceFilterForm(request.POST)

            if form.is_valid():

                year = form.cleaned_data["year"]
                subject = form.cleaned_data["subject"]
                selected_date = form.cleaned_data["date"]
                period_number = form.cleaned_data["period_number"]

                students = (
                    StudentProfile.objects
                    .filter(
                        year=year,
                        user__role="STUDENT",
                        user__is_approved=True,
                        user__is_active=True,
                    )
                    .select_related("user")
                    .order_by("roll_number")
                )

                return render(
                    request,
                    "attendance/mark_attendance.html",
                    {
                        "form": form,
                        "students": students,

                        "selected_year": year,
                        "selected_subject": subject.id,
                        "selected_date": selected_date,
                        "selected_period": period_number,

                        # Important:
                        "student": None,
                    }
                )

        # =================================================
        # SAVE ATTENDANCE
        # =================================================

        elif action == "save":

            year_value = request.POST.get("year")
            subject_id = request.POST.get("subject")
            selected_date = request.POST.get("date")
            period_value = request.POST.get("period_number")

            if not year_value or not subject_id or not selected_date or not period_value:
                messages.error(
                    request,
                    "Please select year, subject, date and period."
                )
                return redirect("mark_attendance")

            try:
                year = int(year_value)
                period_number = int(period_value)
            except ValueError:
                messages.error(
                    request,
                    "Invalid year or period."
                )
                return redirect("mark_attendance")

            try:
                subject = Subject.objects.get(
                    id=subject_id
                )
            except Subject.DoesNotExist:
                messages.error(
                    request,
                    "Selected subject does not exist."
                )
                return redirect("mark_attendance")

            students = (
                StudentProfile.objects
                .filter(
                    year=year,
                    user__role="STUDENT",
                    user__is_approved=True,
                    user__is_active=True,
                )
                .select_related("user")
            )

            for student in students:

                value = request.POST.get(
                    f"attendance_{student.id}"
                )

                Attendance.objects.update_or_create(
                    date=selected_date,
                    period_number=period_number,
                    subject=subject,
                    student=student,
                    defaults={
                        "present": value == "present",
                        "marked_by": request.user,
                    }
                )

            messages.success(
                request,
                "Attendance saved successfully."
            )

            return redirect("mark_attendance")

    # =====================================================
    # FIRST PAGE
    # =====================================================

    form = AttendanceFilterForm()

    return render(
        request,
        "attendance/mark_attendance.html",
        {
            "form": form,

            # Important
            "students": [],

            # Prevent template error
            "student": None,

            "selected_year": None,
            "selected_subject": None,
            "selected_date": None,
            "selected_period": None,
        }
    )


# =========================================================
# STUDENT - MY ATTENDANCE
# =========================================================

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
            "Student profile not found. Please contact the administrator."
        )
        return redirect("dashboard")

    records = (
        Attendance.objects
        .filter(student=student)
        .select_related("subject")
        .order_by("-date", "period_number")
    )

    return render(
        request,
        "attendance/my_attendance.html",
        {
            "student": student,
            "records": records,
        }
    )