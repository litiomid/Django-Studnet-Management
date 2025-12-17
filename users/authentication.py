from rest_framework import authentication
from rest_framework import exceptions
from users.models import UserProfile


class UserProfileAuthentication(authentication.BaseAuthentication):
    """
    Custom authentication class for UserProfile model.
    Authenticates users based on email and password.
    """
    def authenticate(self, request):
        email = request.data.get('email') or request.query_params.get('email')
        password = request.data.get('password') or request.query_params.get('password')
        
        if not email or not password:
            return None
        
        try:
            user = UserProfile.objects.get(email=email)
        except UserProfile.DoesNotExist:
            raise exceptions.AuthenticationFailed('Invalid email or password.')
        
        if not user.check_password(password):
            raise exceptions.AuthenticationFailed('Invalid email or password.')
        
        return (user, None)



