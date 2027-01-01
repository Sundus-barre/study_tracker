from django import forms
from .models import Course, Assignment

PRIORITY_CHOICES = [
    ("high", "High"),
    ("medium", "Medium"),
    ("low", "Low"),
]

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["code", "name", "instructor"]
        widgets = {
            "code": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. CS101"}),
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Database Systems"}),
            "instructor": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Dr. Sarah Jenkins"}),
        }

class AssignmentForm(forms.ModelForm):
    priority = forms.ChoiceField(
        choices=PRIORITY_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"})
    )

    class Meta:
        model = Assignment
        fields = ["course", "title", "description", "due_date", "priority", "is_completed"]
        widgets = {
            "course": forms.Select(attrs={"class": "form-select"}),
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Assignment title"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Optional notes"}),
            "due_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "is_completed": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["course"].queryset = Course.objects.filter(user=user)
