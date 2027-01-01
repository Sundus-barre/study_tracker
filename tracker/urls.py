from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("course_list/", views.course_list, name = "courses"),
    path("assignments/", views.assignment_list, name = "assignments"),
    path('signup/', views.signup, name='signup'),
]