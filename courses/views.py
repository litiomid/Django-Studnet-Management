from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Course, Enrollment, Attendance, Grade
from .serializers import CourseSerializer, EnrollmentSerializer, AttendanceSerializer, GradeSerializer
from users.permissions import IsAdminOnly, IsTeacherOrAdmin, IsStudentOwner


class CourseViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Course model.
    Provides CRUD operations for courses.
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]
    
    def get_queryset(self):
        queryset = Course.objects.all()
        
        # Filter by code, semester
        code = self.request.query_params.get('code', None)
        semester = self.request.query_params.get('semester', None)
        teacher_id = self.request.query_params.get('teacher_id', None)
        
        if code:
            queryset = queryset.filter(code__icontains=code)
        if semester:
            queryset = queryset.filter(semester__icontains=semester)
        if teacher_id:
            queryset = queryset.filter(teacher_id=teacher_id)
        
        return queryset
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class EnrollmentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Enrollment model.
    Provides CRUD operations for enrollments.
    """
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Enrollment.objects.all()
        
        # Students can only see their own enrollments
        if hasattr(self.request.user, 'role') and self.request.user.role == 'student':
            if hasattr(self.request.user, 'student_profile'):
                queryset = queryset.filter(student=self.request.user.student_profile)
        
        # Filter by course, status
        course_id = self.request.query_params.get('course_id', None)
        status_filter = self.request.query_params.get('status', None)
        student_id = self.request.query_params.get('student_id', None)
        
        if course_id:
            queryset = queryset.filter(course_id=course_id)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        if student_id:
            queryset = queryset.filter(student_id=student_id)
        
        return queryset
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        elif self.request.method == 'POST':
            return [IsAuthenticated(), IsAdminOnly()]
        return [IsAuthenticated(), IsAdminOnly()]


class AttendanceViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Attendance model.
    Provides list and create operations for attendance records.
    """
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]
    
    def get_queryset(self):
        queryset = Attendance.objects.all()
        
        # Students can only see their own attendance
        if hasattr(self.request.user, 'role') and self.request.user.role == 'student':
            if hasattr(self.request.user, 'student_profile'):
                queryset = queryset.filter(enrollment__student=self.request.user.student_profile)
        
        # Filter by enrollment, date
        enrollment_id = self.request.query_params.get('enrollment_id', None)
        date = self.request.query_params.get('date', None)
        
        if enrollment_id:
            queryset = queryset.filter(enrollment_id=enrollment_id)
        if date:
            queryset = queryset.filter(date=date)
        
        return queryset
    
    def get_permissions(self):
        if self.request.method in ['list', 'retrieve']:
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        elif self.request.method == 'POST':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class GradeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Grade model.
    Provides list, create, and update operations for grades.
    """
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Grade.objects.all()
        
        # Students can only see their own grades
        if hasattr(self.request.user, 'role') and self.request.user.role == 'student':
            if hasattr(self.request.user, 'student_profile'):
                queryset = queryset.filter(enrollment__student=self.request.user.student_profile)
        
        # Filter by enrollment
        enrollment_id = self.request.query_params.get('enrollment_id', None)
        if enrollment_id:
            queryset = queryset.filter(enrollment_id=enrollment_id)
        
        return queryset
    
    def get_permissions(self):
        if self.request.method in ['list', 'retrieve']:
            return [IsAuthenticated(), IsStudentOwner()]
        elif self.request.method == 'POST':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        elif self.request.method in ['PUT', 'PATCH']:
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]
