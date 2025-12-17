from rest_framework_simplejwt.tokens import RefreshToken
from users.models import UserProfile


class UserProfileRefreshToken(RefreshToken):
    """
    Custom JWT refresh token for UserProfile model.
    """
    @classmethod
    def for_user(cls, user):
        """
        Generate refresh token for UserProfile.
        Since UserProfile is not a Django User model, we create tokens manually.
        """
        token = cls()
        token['user_id'] = user.id
        token['email'] = user.email
        token['role'] = user.role
        return token



