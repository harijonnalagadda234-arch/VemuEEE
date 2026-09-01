from django.urls import path

from .views import (
    my_attendance,
    student_marks,
)


urlpatterns = [

    path(
        "attendance/",
        my_attendance,
        name="my_attendance"
    ),

    path(
        "marks/",
        student_marks,
        name="student_marks"
    ),

]