from django.urls import path

from .views import (
    add_notification,
    delete_notification,
    mark_all_read,
    mark_notification_read,
    my_notifications,
    notification_list,
)


urlpatterns = [

    path(
        "",
        my_notifications,
        name="my_notifications"
    ),

    path(
        "read/<int:notification_id>/",
        mark_notification_read,
        name="mark_notification_read"
    ),

    path(
        "read-all/",
        mark_all_read,
        name="mark_all_read"
    ),

    path(
        "manage/",
        notification_list,
        name="notification_list"
    ),

    path(
        "add/",
        add_notification,
        name="add_notification"
    ),

    path(
        "delete/<int:notification_id>/",
        delete_notification,
        name="delete_notification"
    ),

]