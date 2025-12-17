from rest_framework import permissions
from users.models import UserProfile


class IsAdminOnly(permissions.BasePermission):
    """
    Permission class that allows access only to admin users.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Check if user is a UserProfile instance with admin role
        if hasattr(request.user, 'role'):
            return request.user.role == 'admin'
        
        # Fallback: check if user is a UserProfile with admin role
        try:
            if isinstance(request.user, UserProfile):
                return request.user.is_admin()
        except:
            pass
        
        return False


class IsTeacherOrAdmin(permissions.BasePermission):
    """
    Permission class that allows access to teachers and admins.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Check if user is a UserProfile instance
        if hasattr(request.user, 'role'):
            return request.user.role in ['admin', 'teacher']
        
        # Fallback: check if user is a UserProfile
        try:
            if isinstance(request.user, UserProfile):
                return request.user.is_admin() or request.user.is_teacher()
        except:
            pass
        
        return False


class IsStudentOwner(permissions.BasePermission):
    """
    Permission class that allows students to access only their own data.
    Admins and teachers have full access.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Admins and teachers have full access
        if hasattr(request.user, 'role'):
            if request.user.role in ['admin', 'teacher']:
                return True
        
        # Students can access their own data
        return hasattr(request.user, 'role') and request.user.role == 'student'
    
    def has_object_permission(self, request, view, obj):
        # Admins and teachers have full access
        if hasattr(request.user, 'role'):
            if request.user.role in ['admin', 'teacher']:
                return True
        
        # Students can only access their own data
        if hasattr(request.user, 'role') and request.user.role == 'student':
            # Check if object is related to the student
            if hasattr(obj, 'student'):
                # For enrollment, attendance, grade objects
                if hasattr(request.user, 'student_profile'):
                    return obj.student == request.user.student_profile
            elif hasattr(obj, 'user'):
                # For student objects
                return obj.user == request.user
            elif isinstance(obj, UserProfile):
                # For user profile objects
                return obj == request.user
        
        return False


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Permission class that allows owners to edit their objects,
    but allows read access to all authenticated users.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed for any authenticated user
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Admins have full access
        if hasattr(request.user, 'role') and request.user.role == 'admin':
            return True
        
        # Write permissions are only allowed to the owner
        if hasattr(obj, 'user'):
            return obj.user == request.user
        elif isinstance(obj, UserProfile):
            return obj == request.user
        
        return False



