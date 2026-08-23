from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from academics.models import Subject
from students.models import StudentProfile

from .models import Mark


@login_required
def enter_marks(request):

    if request.user.role not in ["FACULTY", "ADMIN"]:
        messages.error(
            request,
            "You are not allowed to enter marks."
        )
        return redirect("dashboard")

    if request.method == "POST":

        action = request.POST.get("action")

        # =========================
        # LOAD STUDENTS
        # =========================

        if action == "load":

            year = int(request.POST.get("year"))

            subject_id = request.POST.get("subject")

            component = request.POST.get("component")

            subject = Subject.objects.get(
                id=subject_id
            )

            students = StudentProfile.objects.filter(
                year=year
            ).select_related(
                "user"
            ).order_by(
                "roll_number"
            )

            return render(
                request,
                "marks/enter_marks.html",
                {
                    "subjects": Subject.objects.all().order_by(
                        "year",
                        "name"
                    ),
                    "students": students,
                    "selected_year": year,
                    "selected_subject": subject.id,
                    "selected_component": component,
                }
            )

        # =========================
        # SAVE MARKS
        # =========================

        elif action == "save":

            year = int(
                request.POST.get("year")
            )

            subject_id = request.POST.get(
                "subject"
            )

            component = request.POST.get(
                "component"
            )

            subject = Subject.objects.get(
                id=subject_id
            )

            students = StudentProfile.objects.filter(
                year=year
            )

            for student in students:

                value = request.POST.get(
                    f"marks_{student.id}"
                )

                if value != "":

                    Mark.objects.update_or_create(

                        student=student,

                        subject=subject,

                        component=component,

                        defaults={
                            "marks": value
                        }
                    )

            messages.success(
                request,
                "Marks saved successfully."
            )

            return redirect(
                "enter_marks"
            )

    subjects = Subject.objects.all().order_by(
        "year",
        "name"
    )

    return render(
        request,
        "marks/enter_marks.html",
        {
            "subjects": subjects,
            "components": Mark.COMPONENTS,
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