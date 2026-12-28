from getpass import getpass
from backend.database import Base, engine, SessionLocal, User
from backend.security.passwords import hash_password


def main():
    email = input("Email: ").strip().lower()
    full_name = input("Full name: ").strip()

    if "@" not in email or not full_name:
        print("Invalid email or name.")
        return

    password = getpass("Password: ")
    confirm = getpass("Confirm password: ")

    if password != confirm:
        print("Passwords do not match.")
        return

    if len(password) < 12:
        print("Password must contain at least 12 characters.")
        return

    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        existing = db.query(User).filter_by(email=email).first()

        if existing:
            print("User already exists.")
            return

        user = User(
            email=email,
            full_name=full_name,
            password_hash=hash_password(password),
            role="procurement_officer",
            is_active=True
        )

        db.add(user)
        db.commit()

        print("SUCCESS: Officer account created.")


if __name__ == "__main__":
    main()
