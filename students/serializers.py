from rest_framework import serializers
from .models import Student, Teacher
from users.serializers import UserProfileReadSerializer
from users.models import UserProfile


class StudentSerializer(serializers.ModelSerializer):
    """Serializer for Student model."""
    user = UserProfileReadSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.none(),  # Placeholder, will be set in get_fields
        source='user',
        write_only=True,
        required=False,
        allow_null=True
    )
    
    class Meta:
        model = Student
        fields = ['id', 'user', 'user_id', 'student_id', 'major', 'entry_year', 'status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
        extra_kwargs = {
            'student_id': {'required': True},
        }
    
    def get_fields(self):
        fields = super().get_fields()
        # Set queryset for user_id field
        from users.models import UserProfile
        if 'user_id' in fields:
            fields['user_id'].queryset = UserProfile.objects.filter(role='student')
        return fields
    
    def validate_student_id(self, value):
        """Validate student ID uniqueness."""
        if self.instance and self.instance.student_id == value:
            return value
        if Student.objects.filter(student_id=value).exists():
            raise serializers.ValidationError("A student with this student ID already exists.")
        return value
    
    def validate_entry_year(self, value):
        """Validate entry year range."""
        if not (1900 <= value <= 2100):
            raise serializers.ValidationError("Entry year must be between 1900 and 2100.")
        return value


class TeacherSerializer(serializers.ModelSerializer):
    """Serializer for Teacher model."""
    user = UserProfileReadSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.none(),  # Placeholder, will be set in get_fields
        source='user',
        write_only=True,
        required=False,
        allow_null=True
    )
    
    class Meta:
        model = Teacher
        fields = ['id', 'user', 'user_id', 'department', 'hire_date', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_fields(self):
        fields = super().get_fields()
        # Set queryset for user_id field
        from users.models import UserProfile
        if 'user_id' in fields:
            fields['user_id'].queryset = UserProfile.objects.filter(role='teacher')
        return fields

