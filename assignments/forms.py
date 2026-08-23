from django import forms

from .models import (
    Assignment,
    AssignmentSubmission,
)


class AssignmentForm(forms.ModelForm):

    class Meta:

        model = Assignment

        fields = [
            "subject",
            "title",
            "description",
            "year",
            "deadline",
            "max_marks",
            "reference_file",
        ]

        widgets = {

            "deadline": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "rows": 4
                }
            ),

        }


class AssignmentSubmissionForm(forms.ModelForm):

    class Meta:

        model = AssignmentSubmission

        fields = [
            "pdf_file"
        ]

        widgets = {

            "pdf_file": forms.ClearableFileInput(
                attrs={
                    "accept": "application/pdf"
                }
            )

        }


    def clean_pdf_file(self):

        pdf_file = self.cleaned_data["pdf_file"]

        if not pdf_file.name.lower().endswith(".pdf"):

            raise forms.ValidationError(
                "Only PDF files are allowed."
            )

        return pdf_file