from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Student, Teacher
from .serializers import StudentSerializer, TeacherSerializer
from users.permissions import IsAdminOnly, IsTeacherOrAdmin, IsStudentOwner


class StudentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Student model.
    Provides CRUD operations for students.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]
    
    def get_queryset(self):
        queryset = Student.objects.all()
        
        # Students can only see their own profile
        if hasattr(self.request.user, 'role') and self.request.user.role == 'student':
            if hasattr(self.request.user, 'student_profile'):
                queryset = queryset.filter(user=self.request.user)
        
        # Filter by major, status, entry_year
        major = self.request.query_params.get('major', None)
        status_filter = self.request.query_params.get('status', None)
        entry_year = self.request.query_params.get('entry_year', None)
        
        if major:
            queryset = queryset.filter(major__icontains=major)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        if entry_year:
            queryset = queryset.filter(entry_year=entry_year)
        
        return queryset
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        elif self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdminOnly()]
        return [IsAuthenticated()]


class TeacherViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Teacher model.
    Provides CRUD operations for teachers.
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        elif self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsAdminOnly()]
        return [IsAuthenticated()]
