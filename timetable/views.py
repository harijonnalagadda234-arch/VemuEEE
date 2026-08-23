from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from .forms import TimetableForm
from .models import Timetable


@login_required
def timetable_list(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to manage timetable."
        )

        return redirect("dashboard")

    timetables = Timetable.objects.select_related(
        "subject"
    ).order_by(
        "year",
        "day",
        "start_time"
    )

    return render(
        request,
        "timetable/timetable_list.html",
        {
            "timetables": timetables,
        }
    )


@login_required
def add_timetable(request):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to add timetable."
        )

        return redirect("dashboard")

    if request.method == "POST":

        form = TimetableForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Timetable entry added successfully."
            )

            return redirect(
                "timetable_list"
            )

    else:

        form = TimetableForm()

    return render(
        request,
        "timetable/add_timetable.html",
        {
            "form": form,
        }
    )


@login_required
def edit_timetable(
    request,
    timetable_id
):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to edit timetable."
        )

        return redirect("dashboard")

    timetable = get_object_or_404(
        Timetable,
        id=timetable_id
    )

    if request.method == "POST":

        form = TimetableForm(
            request.POST,
            instance=timetable
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Timetable updated successfully."
            )

            return redirect(
                "timetable_list"
            )

    else:

        form = TimetableForm(
            instance=timetable
        )

    return render(
        request,
        "timetable/edit_timetable.html",
        {
            "form": form,
            "timetable": timetable,
        }
    )


@login_required
def delete_timetable(
    request,
    timetable_id
):

    if request.user.role not in [
        "FACULTY",
        "ADMIN",
    ]:

        messages.error(
            request,
            "You are not allowed to delete timetable."
        )

        return redirect("dashboard")

    timetable = get_object_or_404(
        Timetable,
        id=timetable_id
    )

    timetable.delete()

    messages.success(
        request,
        "Timetable entry deleted."
    )

    return redirect(
        "timetable_list"
    )


@login_required
def my_timetable(request):

    if request.user.role != "STUDENT":

        messages.error(
            request,
            "Only students can view their timetable."
        )

        return redirect("dashboard")

    try:

        year = request.user.studentprofile.year

    except AttributeError:

        from students.models import StudentProfile

        try:

            student = StudentProfile.objects.get(
                user=request.user
            )

            year = student.year

        except StudentProfile.DoesNotExist:

            messages.error(
                request,
                "Student profile not found."
            )

            return redirect("dashboard")

    timetables = Timetable.objects.filter(
        year=year
    ).select_related(
        "subject"
    ).order_by(
        "day",
        "start_time"
    )

    return render(
        request,
        "timetable/my_timetable.html",
        {
            "timetables": timetables,
            "year": year,
        }
    )