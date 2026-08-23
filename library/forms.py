from django import forms

from .models import Book, BookIssue


class BookForm(forms.ModelForm):

    class Meta:

        model = Book

        fields = [
            "title",
            "author",
            "isbn",
            "category",
            "quantity",
            "available_quantity",
        ]


class BookIssueForm(forms.ModelForm):

    class Meta:

        model = BookIssue

        fields = [
            "book",
            "student",
            "due_date",
        ]

        widgets = {

            "due_date": forms.DateInput(
                attrs={
                    "type": "date"
                }
            ),

        }