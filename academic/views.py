from django.shortcuts import render
from rest_framework import viewsets
from .models import Teacher, Course, Student
from .serializers import TeacherSerializer, CourseSerializer, StudentSerializer

def home(request):
    return render(request, 'academic/courses.html')

def students_view(request):
    return render(request, 'academic/students.html')

def teachers_view(request):
    return render(request, 'academic/teachers.html')

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer