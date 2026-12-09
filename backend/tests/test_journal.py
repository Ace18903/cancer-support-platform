from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.auth import get_db
from app.main import app
from app.models import Base


def test_journal_is_private():
    engine = create_engine("sqlite://", poolclass=StaticPool,
                           connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)

    def test_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    client = TestClient(app)

    def login(email):
        password = "fake-password-123"
        client.post("/register", json={"email": email, "password": password,
                                       "adult": True, "consent": True})
        r = client.post("/login", data={"username": email, "password": password})
        return {"Authorization": f"Bearer {r.json()['access_token']}"}

    alice, bob = login("alice@example.com"), login("bob@example.com")
    item = client.post("/journal", headers=alice,
                       json={"body": "A quiet day"}).json()["id"]

    assert client.get("/journal").status_code == 401
    assert client.get("/journal", headers=bob).json() == []
    assert client.delete(f"/journal/{item}", headers=bob).status_code == 404
    assert len(client.get("/journal", headers=alice).json()) == 1

    app.dependency_overrides.clear()
