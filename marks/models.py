from django.db import models
from academics.models import Subject
from students.models import StudentProfile

class Mark(models.Model):
    COMPONENTS = [("MID1","Mid-1"),("MID2","Mid-2"),("ASSIGNMENT","Assignment"),("LAB","Lab"),("SEMESTER","Semester")]
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    component = models.CharField(max_length=20, choices=COMPONENTS)
    marks = models.DecimalField(max_digits=6, decimal_places=2)
    updated_at = models.DateTimeField(auto_now=True)
