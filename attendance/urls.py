from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AttendanceSessionViewSet, AttendanceRecordViewSet, AttendanceCSVExportView

router = DefaultRouter()
router.register(r'sessions', AttendanceSessionViewSet)
router.register(r'records', AttendanceRecordViewSet)

urlpatterns = [
    path('sessions/<int:session_id>/export/', AttendanceCSVExportView.as_view(), name='attendance-export'),
    path('', include(router.urls)),
]
