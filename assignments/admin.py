from django.contrib import admin
from .models import Assignment, AssignmentSubmission, FacultyAddedAssignment
admin.site.register([Assignment, AssignmentSubmission, FacultyAddedAssignment])
