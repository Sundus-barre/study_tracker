from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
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


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})

@login_required
def dashboard(request):
    user_courses = Course.objects.filter(user=request.user)
    user_assignments = Assignment.objects.filter(course__user=request.user)

    total_courses = user_courses.count()
    pending_count = user_assignments.filter(is_completed=False).count()
    completed_count = user_assignments.filter(is_completed=True).count()
    upcoming_assignments = user_assignments.filter(is_completed=False).order_by('due_date')

    context = {
        'total_courses': total_courses,
        'pending_count': pending_count,
        'completed_count': completed_count,
        'upcoming_assignments': upcoming_assignments,
    }
    return render(request, 'dashboard.html', context)

@login_required
def assignment_list(request):
    assignments = Assignment.objects.filter(course__user=request.user).order_by('due_date')
    return render(request, 'assignment.html', {'assignments': assignments})

@login_required
def course_list(request):
    courses = Course.objects.filter(user=request.user)
    return render(request, 'courses.html', {'courses': courses})
