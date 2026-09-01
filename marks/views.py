from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from academics.models import Subject
from students.models import StudentProfile

from .models import Mark


# =========================================================
# FACULTY / ADMIN - ENTER MARKS
# =========================================================

@login_required
def enter_marks(request):

    # Only Faculty and Admin
    if request.user.role not in ["FACULTY", "ADMIN"]:
        messages.error(
            request,
            "You are not allowed to enter marks."
        )
        return redirect("dashboard")

    # =====================================================
    # POST
    # =====================================================

    if request.method == "POST":

        action = request.POST.get("action")

        # =================================================
        # LOAD STUDENTS
        # =================================================

        if action == "load":

            try:
                year = int(request.POST.get("year"))
            except (TypeError, ValueError):
                messages.error(
                    request,
                    "Please select a valid year."
                )
                return redirect("enter_marks")

            subject_id = request.POST.get("subject")
            component = request.POST.get("component")

            if not subject_id:
                messages.error(
                    request,
                    "Please select a subject."
                )
                return redirect("enter_marks")

            if not component:
                messages.error(
                    request,
                    "Please select a component."
                )
                return redirect("enter_marks")

            try:
                subject = Subject.objects.get(
                    id=subject_id
                )
            except Subject.DoesNotExist:
                messages.error(
                    request,
                    "Selected subject does not exist."
                )
                return redirect("enter_marks")

            students = (
                StudentProfile.objects
                .filter(
                    year=year,
                    user__role="STUDENT",
                    user__is_active=True,
                )
                .select_related("user")
                .order_by("roll_number")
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
                    "students": students,
                    "components": Mark.COMPONENTS,
                    "selected_year": year,
                    "selected_subject": subject.id,
                    "selected_component": component,
                }
            )

        # =================================================
        # SAVE MARKS
        # =================================================

        elif action == "save":

            try:
                year = int(
                    request.POST.get("year")
                )
            except (TypeError, ValueError):
                messages.error(
                    request,
                    "Invalid year."
                )
                return redirect("enter_marks")

            subject_id = request.POST.get("subject")
            component = request.POST.get("component")

            if not subject_id or not component:
                messages.error(
                    request,
                    "Subject and component are required."
                )
                return redirect("enter_marks")

            try:
                subject = Subject.objects.get(
                    id=subject_id
                )
            except Subject.DoesNotExist:
                messages.error(
                    request,
                    "Selected subject does not exist."
                )
                return redirect("enter_marks")

            students = StudentProfile.objects.filter(
                year=year,
                user__role="STUDENT",
                user__is_active=True,
            )

            for student in students:

                value = request.POST.get(
                    f"marks_{student.id}"
                )

                # Skip empty marks
                if value is None or value.strip() == "":
                    continue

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

    # =====================================================
    # FIRST PAGE
    # =====================================================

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