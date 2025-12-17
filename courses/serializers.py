from rest_framework import serializers
from .models import Course, Enrollment, Attendance, Grade
from students.serializers import StudentSerializer, TeacherSerializer
from students.models import Teacher, Student


class CourseSerializer(serializers.ModelSerializer):
    """Serializer for Course model."""
    teacher = TeacherSerializer(read_only=True)
    teacher_id = serializers.PrimaryKeyRelatedField(
        queryset=Teacher.objects.none(),  # Placeholder, will be set in get_fields
        source='teacher',
        write_only=True
    )
    
    class Meta:
        model = Course
        fields = ['id', 'title', 'code', 'teacher', 'teacher_id', 'credits', 'semester', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
        extra_kwargs = {
            'code': {'required': True},
        }
    
    def get_fields(self):
        fields = super().get_fields()
        # Set queryset for teacher_id field
        from students.models import Teacher
        if 'teacher_id' in fields:
            fields['teacher_id'].queryset = Teacher.objects.all()
        return fields
    
    def validate_code(self, value):
        """Validate course code uniqueness."""
        if self.instance and self.instance.code == value:
            return value
        if Course.objects.filter(code=value).exists():
            raise serializers.ValidationError("A course with this code already exists.")
        return value


class EnrollmentSerializer(serializers.ModelSerializer):
    """Serializer for Enrollment model."""
    student = StudentSerializer(read_only=True)
    course = CourseSerializer(read_only=True)
    student_id = serializers.PrimaryKeyRelatedField(
        queryset=Student.objects.none(),  # Placeholder, will be set in get_fields
        source='student',
        write_only=True
    )
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.none(),  # Placeholder, will be set in get_fields
        source='course',
        write_only=True
    )
    
    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'student_id', 'course', 'course_id', 'enrolled_at', 'status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'enrolled_at', 'created_at', 'updated_at']
    
    def get_fields(self):
        fields = super().get_fields()
        # Set querysets
        from students.models import Student
        from .models import Course
        if 'student_id' in fields:
            fields['student_id'].queryset = Student.objects.all()
        if 'course_id' in fields:
            fields['course_id'].queryset = Course.objects.all()
        return fields
    
    def validate(self, data):
        """Validate enrollment uniqueness."""
        student = data.get('student') or (self.instance.student if self.instance else None)
        course = data.get('course') or (self.instance.course if self.instance else None)
        
        if student and course:
            existing = Enrollment.objects.filter(student=student, course=course)
            if self.instance:
                existing = existing.exclude(pk=self.instance.pk)
            if existing.exists():
                raise serializers.ValidationError({
                    'non_field_errors': ['This student is already enrolled in this course.']
                })
        return data


class AttendanceSerializer(serializers.ModelSerializer):
    """Serializer for Attendance model."""
    enrollment = EnrollmentSerializer(read_only=True)
    enrollment_id = serializers.PrimaryKeyRelatedField(
        queryset=Enrollment.objects.none(),  # Placeholder, will be set in get_fields
        source='enrollment',
        write_only=True
    )
    
    class Meta:
        model = Attendance
        fields = ['id', 'enrollment', 'enrollment_id', 'date', 'present', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_fields(self):
        fields = super().get_fields()
        # Set queryset
        from .models import Enrollment
        if 'enrollment_id' in fields:
            fields['enrollment_id'].queryset = Enrollment.objects.all()
        return fields
    
    def validate_date(self, value):
        """Validate attendance date is not in the future."""
        from django.utils import timezone
        if value > timezone.now().date():
            raise serializers.ValidationError("Attendance date cannot be in the future.")
        return value
    
    def validate(self, data):
        """Validate attendance uniqueness per enrollment and date."""
        enrollment = data.get('enrollment') or (self.instance.enrollment if self.instance else None)
        date = data.get('date') or (self.instance.date if self.instance else None)
        
        if enrollment and date:
            existing = Attendance.objects.filter(enrollment=enrollment, date=date)
            if self.instance:
                existing = existing.exclude(pk=self.instance.pk)
            if existing.exists():
                raise serializers.ValidationError({
                    'non_field_errors': ['Attendance record already exists for this enrollment and date.']
                })
        return data


class GradeSerializer(serializers.ModelSerializer):
    """Serializer for Grade model."""
    enrollment = EnrollmentSerializer(read_only=True)
    enrollment_id = serializers.PrimaryKeyRelatedField(
        queryset=Enrollment.objects.none(),  # Placeholder, will be set in get_fields
        source='enrollment',
        write_only=True
    )
    
    class Meta:
        model = Grade
        fields = ['id', 'enrollment', 'enrollment_id', 'score', 'letter_grade', 'created_at', 'updated_at']
        read_only_fields = ['id', 'letter_grade', 'created_at', 'updated_at']
    
    def get_fields(self):
        fields = super().get_fields()
        # Set queryset
        from .models import Enrollment
        if 'enrollment_id' in fields:
            fields['enrollment_id'].queryset = Enrollment.objects.all()
        return fields
    
    def validate_score(self, value):
        """Validate score is between 0 and 100."""
        if not (0 <= value <= 100):
            raise serializers.ValidationError("Score must be between 0 and 100.")
        return value

