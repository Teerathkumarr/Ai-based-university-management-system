from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import AttendanceSession, AttendanceRecord
from .serializers import AttendanceSessionSerializer, AttendanceRecordSerializer
from django.http import HttpResponse
import csv

class AttendanceSessionViewSet(viewsets.ModelViewSet):
    queryset = AttendanceSession.objects.all()
    serializer_class = AttendanceSessionSerializer

class AttendanceRecordViewSet(viewsets.ModelViewSet):
    queryset = AttendanceRecord.objects.all()
    serializer_class = AttendanceRecordSerializer

class AttendanceCSVExportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, session_id):
        if request.user.role not in ['admin', 'teacher']:
            return Response({'error': 'Unauthorized'}, status=403)
            
        try:
            session = AttendanceSession.objects.get(id=session_id)
        except AttendanceSession.DoesNotExist:
            return Response({'error': 'Session not found'}, status=404)
            
        records = AttendanceRecord.objects.filter(session=session).select_related('student')
        
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="attendance_{session.course.code}_{session.date}.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Student ID', 'Username', 'Email', 'Status', 'Remarks'])
        
        for record in records:
            writer.writerow([record.student.id, record.student.username, record.student.email, record.status, record.remarks or ''])
            
        return response
