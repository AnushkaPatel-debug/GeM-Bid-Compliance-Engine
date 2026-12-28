import jwt

from fastapi import Depends, HTTPException, Header
from sqlalchemy.orm import Session

from backend.database import User, get_db
from backend.security.tokens import decode_access_token


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db)
):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    token = authorization.split(" ", 1)[1]

    try:
        payload = decode_access_token(token)
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError, KeyError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user = db.query(User).filter_by(id=user_id).first()

    if not user or not user.is_active:
        raise HTTPException(
            status_code=401,
            detail="Account unavailable"
        )

    return user


def require_officer(user: User = Depends(get_current_user)):
    if user.role not in ("procurement_officer", "admin"):
        raise HTTPException(
            status_code=403,
            detail="Insufficient permissions"
        )

    return user


def require_admin(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Administrator access required"
        )

    return user
