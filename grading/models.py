from django.db import models
from django.conf import settings
from academics.models import Course, Batch, Semester

class GradeCollection(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE)
    exam_type = models.CharField(max_length=50) # e.g., Midterm, Final, Assignment 1
    total_marks = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.course.name} - {self.exam_type} ({self.batch.name})"

class StudentGrade(models.Model):
    collection = models.ForeignKey(GradeCollection, on_delete=models.CASCADE, related_name='grades')
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2)
    feedback = models.TextField(blank=True, null=True)

    @property
    def percentage(self):
        if self.collection.total_marks > 0:
            return (self.marks_obtained / self.collection.total_marks) * 100
        return 0

    def __str__(self):
        return f"{self.student.username} - {self.collection.exam_type} - {self.marks_obtained}/{self.collection.total_marks}"
