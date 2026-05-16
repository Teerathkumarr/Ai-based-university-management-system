from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (DepartmentViewSet, SemesterViewSet, BatchViewSet, 
                    CourseViewSet, StudentEnrollmentViewSet, CourseAssignmentViewSet)

router = DefaultRouter()
router.register(r'departments', DepartmentViewSet)
router.register(r'semesters', SemesterViewSet)
router.register(r'batches', BatchViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'enrollments', StudentEnrollmentViewSet)
router.register(r'assignments', CourseAssignmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
