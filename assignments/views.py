from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from students.models import StudentProfile

from .forms import (
    AssignmentForm,
    AssignmentSubmissionForm,
)

from .models import (
    Assignment,
    AssignmentSubmission,
    FacultyAddedAssignment,
)


# =========================================================
# FACULTY / ADMIN - ASSIGNMENT LIST
# =========================================================

@login_required
def faculty_assignments(request):

    if request.user.role not in ["FACULTY", "ADMIN"]:

        messages.error(
            request,
            "You are not allowed to manage assignments."
        )

        return redirect("dashboard")

    assignments = (
        Assignment.objects
        .filter(created_by=request.user)
        .select_related("subject")
        .order_by("-deadline")
    )

    return render(
        request,
        "assignments/faculty_assignments.html",
        {
            "assignments": assignments,
        }
    )


# =========================================================
# FACULTY / ADMIN - CREATE ASSIGNMENT
# =========================================================

@login_required
def create_assignment(request):

    if request.user.role not in ["FACULTY", "ADMIN"]:

        messages.error(
            request,
            "You are not allowed to create assignments."
        )

        return redirect("dashboard")

    if request.method == "POST":

        form = AssignmentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            assignment = form.save(
                commit=False
            )

            assignment.created_by = request.user

            assignment.save()

            messages.success(
                request,
                "Assignment created successfully."
            )

            return redirect(
                "faculty_assignments"
            )

    else:

        form = AssignmentForm()

    return render(
        request,
        "assignments/create_assignment.html",
        {
            "form": form,
        }
    )


# =========================================================
# STUDENT - VIEW ASSIGNMENTS
# =========================================================

@login_required
def student_assignments(request):

    if request.user.role != "STUDENT":

        messages.error(
            request,
            "Only students can view assignments."
        )

        return redirect("dashboard")

    try:

        student = StudentProfile.objects.get(
            user=request.user
        )

    except StudentProfile.DoesNotExist:

        messages.error(
            request,
            "Your student profile has not been created yet."
        )

        return redirect("dashboard")

    assignments = (
        Assignment.objects
        .filter(year=student.year)
        .select_related("subject")
        .order_by("deadline")
    )

    for assignment in assignments:

        assignment.student_submission = (
            AssignmentSubmission.objects
            .filter(
                assignment=assignment,
                student=student
            )
            .first()
        )

    faculty_assignments = (
        FacultyAddedAssignment.objects
        .filter(student=student)
        .select_related("subject")
        .order_by("-added_at")
    )

    return render(
        request,
        "assignments/student_assignments.html",
        {
            "student": student,
            "assignments": assignments,
            "faculty_assignments": faculty_assignments,
        }
    )


# =========================================================
# STUDENT - SUBMIT ASSIGNMENT
# =========================================================

@login_required
def submit_assignment(
    request,
    assignment_id
):

    if request.user.role != "STUDENT":

        messages.error(
            request,
            "Only students can submit assignments."
        )

        return redirect("dashboard")

    try:

        student = StudentProfile.objects.get(
            user=request.user
        )

    except StudentProfile.DoesNotExist:

        messages.error(
            request,
            "Your student profile has not been created yet."
        )

        return redirect("dashboard")

    assignment = get_object_or_404(
        Assignment,
        id=assignment_id
    )

    if assignment.year != student.year:

        messages.error(
            request,
            "This assignment is not for your year."
        )

        return redirect(
            "student_assignments"
        )

    existing_submission = (
        AssignmentSubmission.objects
        .filter(
            assignment=assignment,
            student=student
        )
        .first()
    )

    if request.method == "POST":

        form = AssignmentSubmissionForm(
            request.POST,
            request.FILES,
            instance=existing_submission
        )

        if form.is_valid():

            submission = form.save(
                commit=False
            )

            submission.assignment = assignment
            submission.student = student

            submission.save()

            messages.success(
                request,
                "Assignment submitted successfully."
            )

            return redirect(
                "student_assignments"
            )

    else:

        form = AssignmentSubmissionForm(
            instance=existing_submission
        )

    return render(
        request,
        "assignments/submit_assignment.html",
        {
            "assignment": assignment,
            "form": form,
            "existing_submission": existing_submission,
        }
    )