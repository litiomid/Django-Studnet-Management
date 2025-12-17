from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from students.models import Student, Teacher


class Course(models.Model):
    """
    Course model representing academic courses.
    Each course is taught by a teacher and has a unique course code.
    """
    title = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True, db_index=True)
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='courses'
    )
    credits = models.IntegerField()
    semester = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'courses'
        ordering = ['code']
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'
    
    def __str__(self):
        return f"{self.code} - {self.title}"


class Enrollment(models.Model):
    """
    Enrollment model linking students to courses.
    Tracks enrollment status and prevents duplicate enrollments.
    """
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('dropped', 'Dropped'),
        ('completed', 'Completed'),
    ]
    
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'enrollments'
        unique_together = ['student', 'course']  # Prevent duplicate enrollments
        ordering = ['-enrolled_at']
        verbose_name = 'Enrollment'
        verbose_name_plural = 'Enrollments'
    
    def __str__(self):
        return f"{self.student.student_id} - {self.course.code} ({self.status})"


class Attendance(models.Model):
    """
    Attendance model tracking student attendance for enrolled courses.
    Prevents future-dated attendance records.
    """
    enrollment = models.ForeignKey(
        Enrollment,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )
    date = models.DateField()
    present = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'attendance'
        unique_together = ['enrollment', 'date']  # One record per enrollment per date
        ordering = ['-date']
        verbose_name = 'Attendance'
        verbose_name_plural = 'Attendance Records'
    
    def __str__(self):
        status = "Present" if self.present else "Absent"
        return f"{self.enrollment.student.student_id} - {self.date} ({status})"
    
    def clean(self):
        """Validate attendance data."""
        if self.date > timezone.now().date():
            raise ValidationError("Attendance date cannot be in the future.")
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


class Grade(models.Model):
    """
    Grade model tracking student grades for enrolled courses.
    Automatically calculates letter grade based on score.
    """
    LETTER_GRADES = {
        (90, 100): 'A',
        (80, 89): 'B',
        (70, 79): 'C',
        (60, 69): 'D',
        (0, 59): 'F',
    }
    
    enrollment = models.ForeignKey(
        Enrollment,
        on_delete=models.CASCADE,
        related_name='grades'
    )
    score = models.IntegerField()
    letter_grade = models.CharField(max_length=2, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'grades'
        ordering = ['-score']
        verbose_name = 'Grade'
        verbose_name_plural = 'Grades'
    
    def __str__(self):
        return f"{self.enrollment.student.student_id} - {self.enrollment.course.code}: {self.score} ({self.letter_grade})"
    
    def calculate_letter_grade(self):
        """Calculate letter grade based on score."""
        for (min_score, max_score), letter in self.LETTER_GRADES.items():
            if min_score <= self.score <= max_score:
                return letter
        return 'F'
    
    def clean(self):
        """Validate grade data."""
        if not (0 <= self.score <= 100):
            raise ValidationError("Score must be between 0 and 100.")
    
    def save(self, *args, **kwargs):
        self.full_clean()
        if not self.letter_grade:
            self.letter_grade = self.calculate_letter_grade()
        super().save(*args, **kwargs)
