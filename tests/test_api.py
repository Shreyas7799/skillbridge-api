from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_signup_and_login():
    # Signup
    res = client.post("/auth/signup", json={
        "name": "Test User",
        "email": "test1@test.com",
        "password": "1234",
        "role": "trainer"
    })
    assert res.status_code == 200

    # Login
    res = client.post("/auth/login", json={
        "email": "test1@test.com",
        "password": "1234"
    })
    assert res.status_code == 200
    assert "token" in res.json()


def test_create_batch():
    # Login
    res = client.post("/auth/login", json={
        "email": "test1@test.com",
        "password": "1234"
    })
    token = res.json()["token"]

    res = client.post(
        "/batches/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Batch Test", "institution_id": 1}
    )
    assert res.status_code == 200


def test_create_session():
    res = client.post("/auth/login", json={
        "email": "test1@test.com",
        "password": "1234"
    })
    token = res.json()["token"]

    res = client.post(
        "/sessions/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": "Session Test",
            "date": "2026-01-01",
            "start_time": "10:00",
            "end_time": "12:00",
            "batch_id": 1
        }
    )
    assert res.status_code == 200


def test_unauthorized_access():
    res = client.post("/batches/", json={
        "name": "Fail Batch",
        "institution_id": 1
    })
    assert res.status_code == 401


def test_invalid_login():
    res = client.post("/auth/login", json={
        "email": "wrong@test.com",
        "password": "wrong"
    })
    assert res.status_code == 401