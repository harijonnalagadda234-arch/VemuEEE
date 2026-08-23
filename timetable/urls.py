from django.urls import path

from .views import (
    add_timetable,
    delete_timetable,
    edit_timetable,
    my_timetable,
    timetable_list,
)


urlpatterns = [

    path(
        "",
        timetable_list,
        name="timetable_list"
    ),

    path(
        "add/",
        add_timetable,
        name="add_timetable"
    ),

    path(
        "edit/<int:timetable_id>/",
        edit_timetable,
        name="edit_timetable"
    ),

    path(
        "delete/<int:timetable_id>/",
        delete_timetable,
        name="delete_timetable"
    ),

    path(
        "my/",
        my_timetable,
        name="my_timetable"
    ),

]