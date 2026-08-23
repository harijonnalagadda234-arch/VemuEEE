from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from .forms import NotificationForm
from .models import Notification


@login_required
def my_notifications(request):

    notifications = Notification.objects.filter(
        recipient=request.user
    )

    return render(
        request,
        "notifications/my_notifications.html",
        {
            "notifications": notifications,
        }
    )


@login_required
def mark_notification_read(
    request,
    notification_id
):

    notification = get_object_or_404(
        Notification,
        id=notification_id,
        recipient=request.user
    )

    notification.is_read = True
    notification.save()

    return redirect(
        "my_notifications"
    )


@login_required
def mark_all_read(request):

    Notification.objects.filter(
        recipient=request.user,
        is_read=False
    ).update(
        is_read=True
    )

    return redirect(
        "my_notifications"
    )


@login_required
def notification_list(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to manage notifications."
        )

        return redirect("dashboard")

    notifications = Notification.objects.select_related(
        "recipient"
    )

    return render(
        request,
        "notifications/notification_list.html",
        {
            "notifications": notifications,
        }
    )


@login_required
def add_notification(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to create notifications."
        )

        return redirect("dashboard")

    if request.method == "POST":

        form = NotificationForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Notification sent successfully."
            )

            return redirect(
                "notification_list"
            )

    else:

        form = NotificationForm()

    return render(
        request,
        "notifications/add_notification.html",
        {
            "form": form,
        }
    )


@login_required
def delete_notification(
    request,
    notification_id
):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to delete notifications."
        )

        return redirect("dashboard")

    notification = get_object_or_404(
        Notification,
        id=notification_id
    )

    notification.delete()

    messages.success(
        request,
        "Notification deleted."
    )

    return redirect(
        "notification_list"
    )