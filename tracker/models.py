from django.db import models

class Course(models.Model):
    code = models.CharField(max_length=15)
    name = models.CharField(max_length=100)
    instructor = models.CharField(max_length=100 )
    credits = models.IntegerField(default=3)

    def __str__(self):
        return self.name 

class Assignment(models.Model):
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    due_date = models.DateField()
    priority = models.CharField(max_length=20,default="medium")
    is_completed = models.BooleanField(default=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
