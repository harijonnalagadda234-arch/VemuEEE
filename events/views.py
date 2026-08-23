from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from .forms import EventForm
from .models import Event


@login_required
def event_list(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to manage events."
        )

        return redirect("dashboard")

    events = Event.objects.select_related(
        "created_by"
    ).order_by(
        "event_date",
        "start_time"
    )

    return render(
        request,
        "events/event_list.html",
        {
            "events": events,
        }
    )


@login_required
def add_event(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to add events."
        )

        return redirect("dashboard")

    if request.method == "POST":

        form = EventForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            event = form.save(
                commit=False
            )

            event.created_by = request.user

            event.save()

            messages.success(
                request,
                "Event added successfully."
            )

            return redirect(
                "event_list"
            )

    else:

        form = EventForm()

    return render(
        request,
        "events/add_event.html",
        {
            "form": form,
        }
    )


@login_required
def edit_event(request, event_id):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to edit events."
        )

        return redirect("dashboard")

    event = get_object_or_404(
        Event,
        id=event_id
    )

    if request.method == "POST":

        form = EventForm(
            request.POST,
            request.FILES,
            instance=event
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Event updated successfully."
            )

            return redirect(
                "event_list"
            )

    else:

        form = EventForm(
            instance=event
        )

    return render(
        request,
        "events/edit_event.html",
        {
            "form": form,
            "event": event,
        }
    )


@login_required
def delete_event(request, event_id):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to delete events."
        )

        return redirect("dashboard")

    event = get_object_or_404(
        Event,
        id=event_id
    )

    event.delete()

    messages.success(
        request,
        "Event deleted successfully."
    )

    return redirect(
        "event_list"
    )


@login_required
def my_events(request):

    events = Event.objects.all().order_by(
        "event_date",
        "start_time"
    )

    return render(
        request,
        "events/my_events.html",
        {
            "events": events,
        }
    )