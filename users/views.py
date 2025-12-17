from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from users.models import UserProfile
from users.serializers import UserProfileSerializer, UserProfileReadSerializer
from users.permissions import IsAdminOnly, IsOwnerOrReadOnly


class UserProfileViewSet(viewsets.ModelViewSet):
    """
    ViewSet for UserProfile model.
    Provides CRUD operations for user profiles.
    """
    queryset = UserProfile.objects.all()
    permission_classes = [IsAuthenticated, IsAdminOnly]
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return UserProfileReadSerializer
        return UserProfileSerializer
    
    @action(detail=False, methods=['post'], permission_classes=[])
    def register(self, request):
        """
        Public registration endpoint.
        POST /api/users/register/
        """
        serializer = UserProfileSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get', 'put', 'patch'], permission_classes=[IsAuthenticated, IsOwnerOrReadOnly])
    def me(self, request, pk=None):
        """
        Get or update current user's profile.
        GET/PUT/PATCH /api/users/{id}/me/
        """
        if pk != 'me':
            return Response(
                {'error': 'Use /api/users/me/me/ to access your profile.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get current user
        user = None
        if hasattr(request, 'auth') and request.auth:
            try:
                user_id = request.auth.get('user_id')
                if user_id:
                    user = UserProfile.objects.get(id=user_id)
            except:
                pass
        
        if not user and hasattr(request, 'user') and isinstance(request.user, UserProfile):
            user = request.user
        
        if not user:
            return Response(
                {'error': 'User not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        if request.method == 'GET':
            serializer = UserProfileReadSerializer(user)
            return Response(serializer.data)
        else:
            serializer = UserProfileSerializer(user, data=request.data, partial=request.method == 'PATCH')
            if serializer.is_valid():
                serializer.save()
                return Response(UserProfileReadSerializer(user).data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
