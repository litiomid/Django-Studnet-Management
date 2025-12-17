from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from users.models import UserProfile


class UserProfileJWTAuthentication(JWTAuthentication):
    """
    Custom JWT authentication for UserProfile model.
    Extracts user from JWT token and returns UserProfile instance.
    """
    def get_user(self, validated_token):
        """
        Get UserProfile from validated token.
        """
        try:
            user_id = validated_token.get('user_id')
            if user_id:
                user = UserProfile.objects.get(id=user_id)
                return user
        except UserProfile.DoesNotExist:
            raise InvalidToken('User not found')
        except Exception as e:
            raise InvalidToken(f'Token validation failed: {str(e)}')
        
        raise InvalidToken('User ID not found in token')



