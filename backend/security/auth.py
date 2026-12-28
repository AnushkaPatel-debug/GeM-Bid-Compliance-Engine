from sqlalchemy.orm import Session

from backend.database import User
from backend.security.passwords import verify_password
from backend.security.tokens import create_access_token


def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter_by(
        email=email.strip().lower()
    ).first()

    if not user or not user.is_active:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user


def login_user(db: Session, email: str, password: str):
    user = authenticate_user(db, email, password)

    if user is None:
        return None

    return {
        "token": create_access_token(user.id, user.role),
        "token_type": "Bearer",
        "expires_in": 3600,
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role
        }
    }
