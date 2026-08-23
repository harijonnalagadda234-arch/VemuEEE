from django.urls import path

from .views import (
    add_event,
    delete_event,
    edit_event,
    event_list,
    my_events,
)


urlpatterns = [

    path(
        "",
        event_list,
        name="event_list"
    ),

    path(
        "add/",
        add_event,
        name="add_event"
    ),

    path(
        "edit/<int:event_id>/",
        edit_event,
        name="edit_event"
    ),

    path(
        "delete/<int:event_id>/",
        delete_event,
        name="delete_event"
    ),

    path(
        "my/",
        my_events,
        name="my_events"
    ),

]