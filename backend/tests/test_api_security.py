import os
import subprocess
import sys
import tempfile
from pathlib import Path


def test_api_security():
    with tempfile.TemporaryDirectory() as directory:
        env = os.environ.copy()
        env["DATABASE_URL"] = (
            f"sqlite:///{Path(directory) / 'test.db'}"
        )
        env["JWT_SECRET"] = "test-secret-" + "x" * 64

        script = """
from fastapi.testclient import TestClient
from backend.server import app
from backend.database import Base, engine, SessionLocal, User
from backend.security.passwords import hash_password

Base.metadata.create_all(bind=engine)

with SessionLocal() as db:
    db.add(User(
        email="test@example.com",
        full_name="Test Officer",
        password_hash=hash_password("TestPassword123!"),
        role="procurement_officer",
        is_active=True
    ))
    db.commit()

client = TestClient(app)

assert client.get("/api/bids").status_code == 401
assert client.get("/api/auth/me").status_code == 401

assert client.post("/api/auth/token", json={
    "email": "test@example.com",
    "password": "incorrect"
}).status_code == 401

response = client.post("/api/auth/token", json={
    "email": "test@example.com",
    "password": "TestPassword123!"
})

assert response.status_code == 200, response.text

headers = {
    "Authorization": "Bearer " + response.json()["token"]
}

assert client.get("/api/auth/me", headers=headers).status_code == 200
assert client.get("/api/bids", headers=headers).status_code == 200

assert client.post(
    "/api/demo/reset", headers=headers
).status_code == 403

assert client.delete(
    "/api/bids/BID-TEST", headers=headers
).status_code == 403

assert client.get("/api/bids", headers={
    "Authorization": "Bearer invalid-token"
}).status_code == 401

print("PASS: All 9 isolated API security checks")
"""

        subprocess.run(
            [sys.executable, "-c", script],
            env=env,
            check=True
        )
