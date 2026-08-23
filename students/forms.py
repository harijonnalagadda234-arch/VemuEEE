from django import forms

from .models import StudentProfile


class StudentProfileForm(forms.ModelForm):

    class Meta:
        model = StudentProfile

        fields = [
            "roll_number",
            "year",
            "phone",
            "date_of_birth",
            "address",
            "parent_name",
            "parent_phone",
            "admission_year",
        ]

        widgets = {
            "date_of_birth": forms.DateInput(
                attrs={"type": "date"}
            ),

            "address": forms.Textarea(
                attrs={"rows": 3}
            ),
        }