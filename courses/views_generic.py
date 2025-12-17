from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Course, Enrollment, Attendance, Grade
from .serializers import CourseSerializer, EnrollmentSerializer, AttendanceSerializer, GradeSerializer
from users.permissions import IsAdminOnly, IsTeacherOrAdmin, IsStudentOwner


class CourseListCreateView(generics.ListCreateAPIView):
    """
    Generic view for listing and creating courses.
    GET /api/courses/ - List all courses (teachers/admins)
    POST /api/courses/ - Create new course (admin only)
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Generic view for retrieving, updating, and deleting courses.
    GET /api/courses/{id}/ - Retrieve course (teachers/admins)
    PUT /api/courses/{id}/ - Update course (admin only)
    PATCH /api/courses/{id}/ - Partial update course (admin only)
    DELETE /api/courses/{id}/ - Delete course (admin only)
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class EnrollmentListCreateView(generics.ListCreateAPIView):
    """
    Generic view for listing and creating enrollments.
    GET /api/enrollments/ - List all enrollments (teachers/admins, students see own)
    POST /api/enrollments/ - Create new enrollment (admin only)
    """
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class EnrollmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Generic view for retrieving, updating, and deleting enrollments.
    GET /api/enrollments/{id}/ - Retrieve enrollment (teachers/admins, students see own)
    PUT /api/enrollments/{id}/ - Update enrollment (admin only)
    PATCH /api/enrollments/{id}/ - Partial update enrollment (admin only)
    DELETE /api/enrollments/{id}/ - Delete enrollment (admin only)
    """
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsTeacherOrAdmin()]
        return [IsAuthenticated(), IsAdminOnly()]


class AttendanceListCreateView(generics.ListCreateAPIView):
    """
    Generic view for listing and creating attendance records.
    GET /api/attendance/ - List all attendance records (teachers/admins, students see own)
    POST /api/attendance/ - Create new attendance record (teachers/admins)
    """
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated, IsTeacherOrAdmin]


class GradeListCreateView(generics.ListCreateAPIView):
    """
    Generic view for listing and creating grades.
    GET /api/grades/ - List all grades (teachers/admins, students see own)
    POST /api/grades/ - Create new grade (teachers/admins)
    """
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsStudentOwner()]
        return [IsAuthenticated(), IsTeacherOrAdmin()]


class GradeUpdateView(generics.RetrieveUpdateAPIView):
    """
    Generic view for retrieving and updating grades.
    GET /api/grades/{id}/ - Retrieve grade (teachers/admins, students see own)
    PUT /api/grades/{id}/ - Update grade (teachers/admins)
    PATCH /api/grades/{id}/ - Partial update grade (teachers/admins)
    """
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated(), IsStudentOwner()]
        return [IsAuthenticated(), IsTeacherOrAdmin()]



