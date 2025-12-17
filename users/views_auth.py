from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from users.tokens import UserProfileRefreshToken
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from users.models import UserProfile
from users.serializers import UserProfileSerializer, UserProfileReadSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def jwt_login(request):
    """
    JWT Authentication endpoint.
    POST /api/auth/jwt/
    Body: {"email": "user@example.com", "password": "password123"}
    Returns: {"access": "...", "refresh": "..."}
    """
    email = request.data.get('email')
    password = request.data.get('password')
    
    if not email or not password:
        return Response(
            {'error': 'Email and password are required.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        user = UserProfile.objects.get(email=email)
    except UserProfile.DoesNotExist:
        return Response(
            {'error': 'Invalid email or password.'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    if not user.check_password(password):
        return Response(
            {'error': 'Invalid email or password.'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    # Generate JWT tokens using custom token class
    try:
        refresh = UserProfileRefreshToken.for_user(user)
        access_token = refresh.access_token
        access_token['user_id'] = user.id
        access_token['email'] = user.email
        access_token['role'] = user.role
    except:
        # Fallback: create tokens manually
        refresh = RefreshToken()
        refresh['user_id'] = user.id
        refresh['email'] = user.email
        refresh['role'] = user.role
        
        access_token = refresh.access_token
        access_token['user_id'] = user.id
        access_token['email'] = user.email
        access_token['role'] = user.role
    
    return Response({
        'access': str(access_token),
        'refresh': str(refresh),
        'user': UserProfileReadSerializer(user).data
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])
def jwt_refresh(request):
    """
    JWT Token refresh endpoint.
    POST /api/auth/jwt/refresh/
    Body: {"refresh": "..."}
    Returns: {"access": "..."}
    """
    refresh_token = request.data.get('refresh')
    
    if not refresh_token:
        return Response(
            {'error': 'Refresh token is required.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        refresh = RefreshToken(refresh_token)
        access_token = refresh.access_token
        return Response({
            'access': str(access_token)
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {'error': 'Invalid refresh token.'},
            status=status.HTTP_401_UNAUTHORIZED
        )


@api_view(['POST'])
@permission_classes([AllowAny])
def jwt_verify(request):
    """
    JWT Token verification endpoint.
    POST /api/auth/jwt/verify/
    Body: {"token": "..."}
    Returns: {"valid": true/false}
    """
    token = request.data.get('token')
    
    if not token:
        return Response(
            {'error': 'Token is required.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        from rest_framework_simplejwt.tokens import AccessToken
        AccessToken(token)
        return Response({'valid': True}, status=status.HTTP_200_OK)
    except Exception:
        return Response({'valid': False}, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_current_user(request):
    """
    Get current authenticated user information.
    GET /api/auth/me/
    Requires: Authentication header
    Returns: User profile data
    """
    # For JWT authentication, we need to get user from token
    # For other auth methods, request.user should work
    user = None
    
    # Try to get user from JWT token
    if hasattr(request, 'auth') and request.auth:
        try:
            user_id = request.auth.get('user_id')
            if user_id:
                user = UserProfile.objects.get(id=user_id)
        except:
            pass
    
    # Fallback to request.user if available
    if not user and hasattr(request, 'user') and request.user:
        if isinstance(request.user, UserProfile):
            user = request.user
        else:
            # Try to get UserProfile from email
            try:
                if hasattr(request.user, 'email'):
                    user = UserProfile.objects.get(email=request.user.email)
            except:
                pass
    
    if not user:
        return Response(
            {'error': 'User not found.'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    return Response(
        UserProfileReadSerializer(user).data,
        status=status.HTTP_200_OK
    )

