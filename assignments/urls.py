from django.urls import path

from .views import (
    faculty_assignments,
    create_assignment,
    student_assignments,
    submit_assignment,
)


urlpatterns = [

    path(
        "faculty/",
        faculty_assignments,
        name="faculty_assignments"
    ),

    path(
        "create/",
        create_assignment,
        name="create_assignment"
    ),

    path(
        "student/",
        student_assignments,
        name="student_assignments"
    ),

    path(
        "submit/<int:assignment_id>/",
        submit_assignment,
        name="submit_assignment"
    ),

]