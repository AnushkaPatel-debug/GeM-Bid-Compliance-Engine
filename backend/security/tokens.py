import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import jwt
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

ALGORITHM = "HS256"
ISSUER = "bidwise"
AUDIENCE = "bidwise-api"
TOKEN_EXPIRY_MINUTES = 60


def get_secret():
    secret = os.getenv("JWT_SECRET", "")

    if len(secret) < 32:
        raise RuntimeError("A secure JWT_SECRET is required")

    return secret


def create_access_token(user_id: int, role: str):
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "role": role,
        "iat": now,
        "exp": now + timedelta(minutes=TOKEN_EXPIRY_MINUTES),
        "iss": ISSUER,
        "aud": AUDIENCE
    }

    return jwt.encode(
        payload, get_secret(), algorithm=ALGORITHM
    )


def decode_access_token(token: str):
    return jwt.decode(
        token,
        get_secret(),
        algorithms=[ALGORITHM],
        issuer=ISSUER,
        audience=AUDIENCE,
        options={
            "require": ["sub", "role", "iat", "exp", "iss", "aud"]
        }
    )
