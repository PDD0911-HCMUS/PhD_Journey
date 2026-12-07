from datetime import datetime, timedelta, timezone
import os

import jwt


def create_access_token(identity, additional_claims=None, expires_delta=None):
    """Create an HS256 access token without depending on Flask context."""
    lifetime = expires_delta or timedelta(minutes=15)
    now = datetime.now(timezone.utc)
    payload = {
        "sub": str(identity),
        "iat": now,
        "exp": now + lifetime,
        **(additional_claims or {}),
    }
    secret = os.getenv("JWT_SECRET_KEY")
    if not secret:
        raise RuntimeError("JWT_SECRET_KEY environment variable is required")
    return jwt.encode(payload, secret, algorithm="HS256")
