from django.contrib.auth.forms import UserCreationForm

from .models import User


# =====================================================
# STUDENT REGISTRATION FORM
# =====================================================

class StudentRegistrationForm(UserCreationForm):

    class Meta:

        model = User

        fields = [
            "username",
            "college_email",
            "first_name",
            "last_name",
            "profile_photo",
            "password1",
            "password2",
        ]

    def save(self, commit=True):

        user = super().save(commit=False)

        # Always Student
        user.role = User.Role.STUDENT

        # Student needs approval
        user.is_approved = False

        if commit:
            user.save()

        return user


# =====================================================
# FACULTY REGISTRATION FORM
# =====================================================

class FacultyRegistrationForm(UserCreationForm):

    class Meta:

        model = User

        fields = [
            "username",
            "college_email",
            "first_name",
            "last_name",
            "profile_photo",
            "password1",
            "password2",
        ]

    def save(self, commit=True):

        user = super().save(commit=False)

        # Always Faculty
        user.role = User.Role.FACULTY

        # Faculty needs approval
        user.is_approved = False

        if commit:
            user.save()

        return user