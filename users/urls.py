from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserProfileViewSet
from .views_generic import (
    UserProfileListCreateView,
    UserProfileDetailView,
    UserRegistrationView
)
from .views_auth import jwt_login, jwt_refresh, jwt_verify, get_current_user

# Router for ViewSet
router = DefaultRouter()
router.register(r'users', UserProfileViewSet, basename='userprofile')

urlpatterns = [
    # ViewSet routes
    path('', include(router.urls)),
    
    # Generic view routes
    path('users/', UserProfileListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserProfileDetailView.as_view(), name='user-detail'),
    path('users/register/', UserRegistrationView.as_view(), name='user-register'),
    
    # Authentication routes
    path('auth/jwt/', jwt_login, name='jwt-login'),
    path('auth/jwt/refresh/', jwt_refresh, name='jwt-refresh'),
    path('auth/jwt/verify/', jwt_verify, name='jwt-verify'),
    path('auth/me/', get_current_user, name='current-user'),
]



