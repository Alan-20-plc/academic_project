from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'teachers', views.TeacherViewSet)
router.register(r'courses', views.CourseViewSet)
router.register(r'students', views.StudentViewSet)

urlpatterns = [
    path('', views.home, name='home'),
    path('teachers/', views.teachers_view, name='teachers'),
    path('students/', views.students_view, name='students'),
    path('api/', include(router.urls)),
]