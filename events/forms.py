from django import forms

from .models import Event


class EventForm(forms.ModelForm):

    class Meta:

        model = Event

        fields = [
            "title",
            "event_type",
            "description",
            "event_date",
            "start_time",
            "end_time",
            "venue",
            "organizer",
            "image",
        ]

        widgets = {

            "event_date": forms.DateInput(
                attrs={
                    "type": "date"
                }
            ),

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

            "description": forms.Textarea(
                attrs={
                    "rows": 5
                }
            ),
        }