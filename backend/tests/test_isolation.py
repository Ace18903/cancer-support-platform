from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.auth import get_db
from app.main import app
from app.models import Base


def test_users_cannot_touch_each_others_appointments():
    engine = create_engine("sqlite://", poolclass=StaticPool,
                           connect_args={"check_same_thread": False})
    event.listen(engine, "connect",
                 lambda conn, _: conn.execute("PRAGMA foreign_keys=ON"))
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
    r = client.post("/appointments", headers=alice, json={
        "title": "Check-up", "starts_at": "2027-01-10T09:00:00+01:00"})
    assert r.status_code == 201
    item = r.json()["id"]

    assert client.get("/appointments", headers=bob).json() == []
    assert client.delete(f"/appointments/{item}", headers=bob).status_code == 404
    assert len(client.get("/appointments", headers=alice).json()) == 1
    assert client.delete("/me", headers=alice).status_code == 204

    app.dependency_overrides.clear()
