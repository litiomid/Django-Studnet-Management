from django.contrib import admin
from .models import Course, Enrollment, Attendance, Grade


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Admin interface for Course model with filters."""
    list_display = ['code', 'title', 'teacher', 'credits', 'semester', 'created_at']
    list_filter = ['semester', 'credits', 'created_at']
    search_fields = ['code', 'title', 'teacher__user__email', 'teacher__user__first_name', 'teacher__user__last_name']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Course Information', {
            'fields': ('title', 'code', 'teacher', 'credits', 'semester')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    """Admin interface for Enrollment model with filters."""
    list_display = ['student', 'course', 'status', 'enrolled_at', 'created_at']
    list_filter = ['status', 'course', 'enrolled_at', 'created_at']
    search_fields = [
        'student__student_id',
        'student__user__email',
        'course__code',
        'course__title'
    ]
    readonly_fields = ['enrolled_at', 'created_at', 'updated_at']
    fieldsets = (
        ('Enrollment Information', {
            'fields': ('student', 'course', 'status', 'enrolled_at')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    """Admin interface for Attendance model."""
    list_display = ['enrollment', 'date', 'present', 'created_at']
    list_filter = ['present', 'date', 'created_at']
    search_fields = [
        'enrollment__student__student_id',
        'enrollment__course__code',
        'enrollment__course__title'
    ]
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Attendance Information', {
            'fields': ('enrollment', 'date', 'present')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    """Admin interface for Grade model."""
    list_display = ['enrollment', 'score', 'letter_grade', 'created_at']
    list_filter = ['letter_grade', 'created_at']
    search_fields = [
        'enrollment__student__student_id',
        'enrollment__course__code',
        'enrollment__course__title'
    ]
    readonly_fields = ['letter_grade', 'created_at', 'updated_at']
    fieldsets = (
        ('Grade Information', {
            'fields': ('enrollment', 'score', 'letter_grade')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
