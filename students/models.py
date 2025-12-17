from django.db import models
from django.core.exceptions import ValidationError
from users.models import UserProfile


class Student(models.Model):
    """
    Student model linked to UserProfile.
    Tracks student-specific information like student ID, major, and status.
    """
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('graduated', 'Graduated'),
    ]
    
    user = models.OneToOneField(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='student_profile',
        limit_choices_to={'role': 'student'}
    )
    student_id = models.CharField(max_length=50, unique=True, db_index=True)
    major = models.CharField(max_length=100)
    entry_year = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'students'
        ordering = ['student_id']
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} ({self.student_id})"
    
    def clean(self):
        """Validate student data."""
        if self.entry_year < 1900 or self.entry_year > 2100:
            raise ValidationError("Entry year must be between 1900 and 2100.")
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


class Teacher(models.Model):
    """
    Teacher model linked to UserProfile.
    Tracks teacher-specific information like department and hire date.
    """
    user = models.OneToOneField(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='teacher_profile',
        limit_choices_to={'role': 'teacher'}
    )
    department = models.CharField(max_length=100)
    hire_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'teachers'
        ordering = ['user__last_name', 'user__first_name']
        verbose_name = 'Teacher'
        verbose_name_plural = 'Teachers'
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} - {self.department}"
