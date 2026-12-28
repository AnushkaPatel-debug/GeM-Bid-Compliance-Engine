import os

from backend.database import SessionLocal, User
from backend.security.passwords import hash_password


def bootstrap_officer():
    email = os.getenv("BOOTSTRAP_EMAIL", "").strip().lower()
    password = os.getenv("BOOTSTRAP_PASSWORD", "")
    name = os.getenv("BOOTSTRAP_NAME", "Demo Officer")

    if not email or not password:
        return

    if len(password) < 12:
        raise RuntimeError("Bootstrap password must be at least 12 characters")

    with SessionLocal() as db:
        existing = db.query(User).filter_by(email=email).first()

        if existing:
            return

        db.add(User(
            email=email,
            full_name=name,
            password_hash=hash_password(password),
            role="procurement_officer",
            is_active=True
        ))

        db.commit()
        print("Bootstrap officer account created successfully")
