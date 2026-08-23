from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect

from academics.models import Subject
from students.models import StudentProfile

from .forms import AttendanceFilterForm
from .models import Attendance


@login_required
def mark_attendance(request):

    # Only Faculty and Admin
    if request.user.role not in ["FACULTY", "ADMIN"]:

        messages.error(
            request,
            "You are not allowed to mark attendance."
        )

        return redirect("dashboard")


    # =========================
    # POST
    # =========================

    if request.method == "POST":

        action = request.POST.get("action")


        # =========================
        # LOAD STUDENTS
        # =========================

        if action == "load":

            form = AttendanceFilterForm(
                request.POST
            )

            if form.is_valid():

                year = int(
                    form.cleaned_data["year"]
                )

                subject = form.cleaned_data[
                    "subject"
                ]

                date = form.cleaned_data[
                    "date"
                ]

                period_number = form.cleaned_data[
                    "period_number"
                ]


                # Get students for selected year
                students = StudentProfile.objects.filter(

                    year=year,

                    user__role="STUDENT",

                    user__is_approved=True,

                    user__is_active=True,

                ).select_related(
                    "user"
                ).order_by(
                    "roll_number"
                )


                return render(

                    request,

                    "attendance/mark_attendance.html",

                    {
                        "form": form,

                        "students": students,

                        "selected_year": year,

                        "selected_subject": subject.id,

                        "selected_date": date,

                        "selected_period": period_number,
                    }
                )


        # =========================
        # SAVE ATTENDANCE
        # =========================

        elif action == "save":

            year = int(
                request.POST.get("year")
            )

            subject_id = request.POST.get(
                "subject"
            )

            date = request.POST.get(
                "date"
            )

            period_number = int(
                request.POST.get(
                    "period_number"
                )
            )


            # Get selected subject
            subject = Subject.objects.get(
                id=subject_id
            )


            # Get students
            students = StudentProfile.objects.filter(

                year=year,

                user__role="STUDENT",

                user__is_approved=True,

                user__is_active=True,

            )


            # Save attendance
            for student in students:

                value = request.POST.get(
                    f"attendance_{student.id}"
                )


                Attendance.objects.update_or_create(

                    date=date,

                    period_number=period_number,

                    subject=subject,

                    student=student,

                    defaults={
                        "present": (
                            value == "present"
                        ),

                        "marked_by": request.user,
                    }
                )


            messages.success(
                request,
                "Attendance saved successfully."
            )


            return redirect(
                "mark_attendance"
            )


    # =========================
    # FIRST PAGE
    # =========================

    form = AttendanceFilterForm()


    return render(

        request,

        "attendance/mark_attendance.html",

        {
            "form": form,
        }
    )