from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from users.models import UserProfile
from users.serializers import UserProfileSerializer, UserProfileReadSerializer
from users.permissions import IsAdminOnly, IsOwnerOrReadOnly


class UserProfileListCreateView(generics.ListCreateAPIView):
    """
    Generic view for listing and creating user profiles.
    GET /api/users/ - List all users (admin only)
    POST /api/users/ - Create new user (admin only)
    """
    queryset = UserProfile.objects.all()
    permission_classes = [IsAuthenticated, IsAdminOnly]
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return UserProfileReadSerializer
        return UserProfileSerializer


class UserProfileDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Generic view for retrieving, updating, and deleting user profiles.
    GET /api/users/{id}/ - Retrieve user (admin or owner)
    PUT /api/users/{id}/ - Update user (admin or owner)
    PATCH /api/users/{id}/ - Partial update user (admin or owner)
    DELETE /api/users/{id}/ - Delete user (admin only)
    """
    queryset = UserProfile.objects.all()
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return UserProfileReadSerializer
        return UserProfileSerializer
    
    def get_permissions(self):
        if self.request.method == 'DELETE':
            return [IsAuthenticated(), IsAdminOnly()]
        return [IsAuthenticated(), IsOwnerOrReadOnly()]


class UserRegistrationView(generics.CreateAPIView):
    """
    Public registration endpoint.
    POST /api/users/register/ - Register new user
    """
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [AllowAny]



