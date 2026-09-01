from django.urls import path
from . import views

urlpatterns = [
    path(
        "my-attendance/",
        views.my_attendance,
        name="my_attendance",
    ),

    path(
        "mark/",
        views.mark_attendance,
        name="mark_attendance",
    ),
]