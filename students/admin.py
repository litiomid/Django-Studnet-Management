from django.contrib import admin
from .models import Student, Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """Admin interface for Student model with filters."""
    list_display = ['student_id', 'user', 'major', 'entry_year', 'status', 'created_at']
    list_filter = ['major', 'status', 'entry_year', 'created_at']
    search_fields = ['student_id', 'user__email', 'user__first_name', 'user__last_name', 'major']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Student Information', {
            'fields': ('user', 'student_id', 'major', 'entry_year', 'status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    """Admin interface for Teacher model."""
    list_display = ['user', 'department', 'hire_date', 'created_at']
    list_filter = ['department', 'hire_date', 'created_at']
    search_fields = ['user__email', 'user__first_name', 'user__last_name', 'department']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Teacher Information', {
            'fields': ('user', 'department', 'hire_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
