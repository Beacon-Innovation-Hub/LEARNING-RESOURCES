"""Short-lived demo bearer tokens; application policy is fixed by server configuration."""
from datetime import datetime, timezone
from uuid import uuid4
import jwt
from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework.authentication import BaseAuthentication, get_authorization_header
from rest_framework.exceptions import AuthenticationFailed

def issue_token(user):
    now = int(datetime.now(timezone.utc).timestamp())
    return jwt.encode({
        "sub": str(user.pk), "iss": settings.JWT_ISSUER, "aud": settings.JWT_AUDIENCE,
        "iat": now, "exp": now + settings.JWT_TTL_SECONDS, "jti": str(uuid4()),
    }, settings.JWT_KEY, algorithm="HS256")

def verify_token(encoded):
    claims = jwt.decode(
        encoded, settings.JWT_KEY, algorithms=["HS256"],
        issuer=settings.JWT_ISSUER, audience=settings.JWT_AUDIENCE,
        options={"require": ["sub", "iss", "aud", "iat", "exp", "jti"]},
    )
    subject = claims["sub"]
    if (not isinstance(subject, str) or not subject.isascii() or not subject.isdecimal()
            or len(subject) > 18 or type(claims["iat"]) is not int or type(claims["exp"]) is not int
            or not 0 < claims["exp"] - claims["iat"] <= settings.JWT_TTL_SECONDS):
        raise jwt.InvalidTokenError("Invalid claim")
    return get_user_model().objects.get(pk=int(subject), is_active=True)

class BearerAuthentication(BaseAuthentication):
    def authenticate(self, request):
        header = get_authorization_header(request).split()
        if not header or header[0].lower() != b"bearer":
            return None
        if len(header) != 2 or len(header[1]) > 4096:
            raise AuthenticationFailed("Invalid or expired credentials.")
        try:
            user = verify_token(header[1])
        except (jwt.InvalidTokenError, get_user_model().DoesNotExist, ValueError, TypeError, OverflowError) as exc:
            raise AuthenticationFailed("Invalid or expired credentials.") from exc
        # No raw token is retained as request.auth or recorded in audit logs.
        return (user, None)

    def authenticate_header(self, request):
        return "Bearer"
