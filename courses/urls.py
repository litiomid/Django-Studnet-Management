from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, EnrollmentViewSet, AttendanceViewSet, GradeViewSet
from .views_generic import (
    CourseListCreateView,
    CourseDetailView,
    EnrollmentListCreateView,
    EnrollmentDetailView,
    AttendanceListCreateView,
    GradeListCreateView,
    GradeUpdateView
)

# Router for ViewSets
router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')
router.register(r'attendance', AttendanceViewSet, basename='attendance')
router.register(r'grades', GradeViewSet, basename='grade')

urlpatterns = [
    # ViewSet routes
    path('', include(router.urls)),
    
    # Generic view routes
    path('courses/', CourseListCreateView.as_view(), name='course-list-create'),
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course-detail'),
    path('enrollments/', EnrollmentListCreateView.as_view(), name='enrollment-list-create'),
    path('enrollments/<int:pk>/', EnrollmentDetailView.as_view(), name='enrollment-detail'),
    path('attendance/', AttendanceListCreateView.as_view(), name='attendance-list-create'),
    path('grades/', GradeListCreateView.as_view(), name='grade-list-create'),
    path('grades/<int:pk>/', GradeUpdateView.as_view(), name='grade-detail'),
]



