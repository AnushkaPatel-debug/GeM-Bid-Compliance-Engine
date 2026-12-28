import pytest
import jwt

from backend.security.passwords import (
    hash_password,
    verify_password
)
from backend.security.tokens import (
    create_access_token,
    decode_access_token
)
from backend.security.dependencies import (
    require_officer,
    require_admin
)
from backend.database import User
from fastapi import HTTPException


@pytest.fixture(autouse=True)
def test_secret(monkeypatch):
    monkeypatch.setenv("JWT_SECRET", "test-secret-" + "x" * 64)


def test_password_hashing():
    password = "TestPassword123!"
    hashed = hash_password(password)

    assert hashed != password
    assert verify_password(password, hashed)


def test_wrong_password():
    hashed = hash_password("CorrectPassword123!")
    assert not verify_password("WrongPassword", hashed)


def test_unique_password_salts():
    password = "TestPassword123!"
    assert hash_password(password) != hash_password(password)


def test_jwt_identity():
    token = create_access_token(1, "procurement_officer")
    payload = decode_access_token(token)

    assert payload["sub"] == "1"
    assert payload["role"] == "procurement_officer"


def test_invalid_token():
    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token("invalid-token")


def test_tampered_token():
    token = create_access_token(1, "procurement_officer")

    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token(token + "invalid")


def test_officer_access():
    user = User(role="procurement_officer")
    assert require_officer(user) is user


def test_officer_cannot_access_admin():
    user = User(role="procurement_officer")

    with pytest.raises(HTTPException) as exc:
        require_admin(user)

    assert exc.value.status_code == 403


def test_admin_access():
    user = User(role="admin")
    assert require_admin(user) is user


def test_unknown_role_rejected():
    user = User(role="viewer")

    with pytest.raises(HTTPException) as exc:
        require_officer(user)

    assert exc.value.status_code == 403
