from django import forms
from academics.models import Subject


class AttendanceFilterForm(forms.Form):

    year = forms.ChoiceField(
        choices=[
            (1, "1st Year"),
            (2, "2nd Year"),
            (3, "3rd Year"),
            (4, "4th Year"),
        ],
        label="Year"
    )

    subject = forms.ModelChoiceField(
        queryset=Subject.objects.all().order_by("year", "name"),
        empty_label="Select Subject",
        label="Subject"
    )

    date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                "type": "date"
            }
        ),
        label="Date"
    )

    period_number = forms.IntegerField(
        min_value=1,
        max_value=12,
        label="Period Number"
    )