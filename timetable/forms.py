from django import forms

from .models import Timetable


class TimetableForm(forms.ModelForm):

    class Meta:

        model = Timetable

        fields = [
            "year",
            "subject",
            "day",
            "start_time",
            "end_time",
            "room",
            "faculty_name",
        ]

        widgets = {

            "start_time": forms.TimeInput(
                attrs={
                    "type": "time"
                }
            ),

            "end_time": forms.TimeInput(
                attrs={
                    "type": "time"
                }
            ),

        }