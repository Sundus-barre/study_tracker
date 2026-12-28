from django.shortcuts import render
from django.http import HttpResponse
from .models import Course, Assignment

def dashboard(request):
    total_courses = Course.objects.count()
    pending_count = Assignment.objects.filter(is_completed=False).count()
    completed_count = Assignment.objects.filter(is_completed=True).count()
    upcoming_assignments = Assignment.objects.filter(is_completed=False).order_by('due_date')
    context = {'total_courses':total_courses, 'pending_count':pending_count,
                'completed_count':completed_count, 'upcoming_assignments':upcoming_assignments}
    return render(request , 'dashboard.html', context)

def assignment_list(request):
    assignments = Assignment.objects.all()
    return render(request, 'assignment.html', {'assignments': assignments})

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses.html', {'courses': courses})
