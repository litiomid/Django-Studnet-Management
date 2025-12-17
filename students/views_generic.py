from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Student, Teacher
from .serializers import StudentSerializer, TeacherSerializer
from users.permissions import IsAdminOnly, IsTeacherOrAdmin


class StudentListCreateView(generics.ListCreateAPIView):
    """
    Generic view for listing and creating students.
    GET /api/students/ - List all students (teachers/admins)
    POST /api/students/ - Create new student (admin only)
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Generic view for retrieving, updating, and deleting students.
    GET /api/students/{id}/ - Retrieve student (teachers/admins)
    PUT /api/students/{id}/ - Update student (admin only)
    PATCH /api/students/{id}/ - Partial update student (admin only)
    DELETE /api/students/{id}/ - Delete student (admin only)
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class TeacherListCreateView(generics.ListCreateAPIView):
    """
    Generic view for listing and creating teachers.
    GET /api/teachers/ - List all teachers (teachers/admins)
    POST /api/teachers/ - Create new teacher (admin only)
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class TeacherDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Generic view for retrieving, updating, and deleting teachers.
    GET /api/teachers/{id}/ - Retrieve teacher (teachers/admins)
    PUT /api/teachers/{id}/ - Update teacher (admin only)
    PATCH /api/teachers/{id}/ - Partial update teacher (admin only)
    DELETE /api/teachers/{id}/ - Delete teacher (admin only)
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]



