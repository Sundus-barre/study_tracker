from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class Course(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    code = models.CharField(max_length=15)
    name = models.CharField(max_length=100)
    instructor = models.CharField(max_length=100 )
    credits = models.IntegerField(default=3)

    def __str__(self):
        return f"{self.code} - {self.name}"

class Assignment(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    due_date = models.DateField()
    priority = models.CharField(max_length=20,default="medium")
    is_completed = models.BooleanField(default=False)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)


    @property
    def is_overdue(self):
        return not self.is_completed and self.due_date < timezone.localdate()
    
    def __str__(self):
        return self.title
