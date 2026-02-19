from itsdangerous import URLSafeTimedSerializer, SignatureExpired, BadSignature
from flask import current_app


def generate_reset_token(email: str) -> str:
    """
    Generate a time-limited password reset token.

    Args:
        email (str): User email

    Returns:
        str: signed token
    """
    serializer = URLSafeTimedSerializer(current_app.config["SECRET_KEY"])
    return serializer.dumps(email, salt="password-reset-salt")


def verify_reset_token(token: str, max_age: int = 3600):
    """
    Verify password reset token.

    Args:
        token (str): reset token
        max_age (int): token expiry in seconds (default 1 hour)

    Returns:
        str | None: email if valid else None
    """
    serializer = URLSafeTimedSerializer(current_app.config["SECRET_KEY"])

    try:
        email = serializer.loads(
            token,
            salt="password-reset-salt",
            max_age=max_age,
        )
        return email

    except SignatureExpired:
        # token valid but expired
        return None

    except BadSignature:
        # token invalid/tampered
        return None
