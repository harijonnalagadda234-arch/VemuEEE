from django import forms

from .models import FacultyProfile


class FacultyProfileForm(forms.ModelForm):

    class Meta:
        model = FacultyProfile

        fields = [
            "employee_id",
            "designation",
            "qualification",
            "phone",
        ]