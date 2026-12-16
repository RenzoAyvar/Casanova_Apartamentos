import os
import hashlib
import secrets
from datetime import timedelta

import pytest
from fastapi.testclient import TestClient

os.environ["CASANOVA_DATABASE_URL"] = "sqlite:///./test_casanova.db"
from app.main import AdminSession, Base, SessionLocal, app, engine, utc_now

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


def admin_client(monkeypatch):
    from argon2 import PasswordHasher
    monkeypatch.setenv("ADMIN_PASSWORD_HASH", PasswordHasher().hash("test-password-only"))
    c = TestClient(app)
    response = c.post("/api/auth/login", json={"password": "test-password-only"}, headers={"Origin":"http://localhost:5173"})
    assert response.status_code == 200
    cookie = response.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=strict" in cookie and "max-age=1800" in cookie
    return c, response.json()["csrf_token"]


def test_public_catalog_and_admin_required(monkeypatch):
    monkeypatch.delenv("ADMIN_PASSWORD_HASH", raising=False)
    assert client.get("/api/buildings").status_code == 200
    assert client.post("/api/buildings", json={}).status_code == 401
    assert client.post("/api/auth/login", json={"password": "x"}, headers={"Origin":"http://localhost:5173"}).status_code == 503


def test_building_apartment_crud_and_conflict(monkeypatch):
    c, csrf = admin_client(monkeypatch)
    headers = {"X-CSRF-Token": csrf, "Origin": "http://localhost:5173"}
    b = c.post("/api/buildings", json={"name":"Torre A","address":"Calle 1","latitude":-90,"longitude":180}, headers=headers)
    assert b.status_code == 201
    bid = b.json()["id"]
    apt_data = {"building_id":bid,"number":"101","floor":1,"area":"60.5","bedrooms":2,"bathrooms":1,"price":"120000","description":"Departamento de prueba","state":"Disponible"}
    a = c.post("/api/apartments", json=apt_data, headers=headers)
    assert a.status_code == 201
    assert c.post("/api/apartments", json=apt_data, headers=headers).status_code == 409
    assert c.delete(f"/api/buildings/{bid}", headers=headers).status_code == 409
    aid = a.json()["id"]
    assert c.put(f"/api/apartments/{aid}", json={**apt_data,"state":"Vendido"}, headers=headers).status_code == 200
    assert c.delete(f"/api/apartments/{aid}", headers=headers).status_code == 204
    assert c.delete(f"/api/buildings/{bid}", headers=headers).status_code == 204


def test_csrf_logout_and_session_revocation(monkeypatch):
    c, csrf = admin_client(monkeypatch)
    assert c.post("/api/buildings", json={"name":"x","address":"y","latitude":0,"longitude":0}).status_code == 403
    assert c.post("/api/auth/logout", headers={"X-CSRF-Token":csrf,"Origin":"http://localhost:5173"}).status_code == 200
    assert c.get("/api/auth/session").status_code == 401


def test_session_rotation_expiration_and_storage(monkeypatch):
    c, _ = admin_client(monkeypatch)
    first = c.cookies.get("casanova_session")
    with SessionLocal() as db:
        first_record = db.get(AdminSession, first)
        assert first_record is not None and first_record.revoked is False
        first_record.expires_at = first_record.created_at
        db.commit()
    assert c.get("/api/auth/session").status_code == 401
    c2, _ = admin_client(monkeypatch)
    second = c2.cookies.get("casanova_session")
    assert second and second != first
    with SessionLocal() as db:
        assert db.get(AdminSession, first).revoked is True
        active = db.get(AdminSession, second)
        assert active is not None and active.revoked is False
        assert (active.expires_at - active.created_at).total_seconds() == 1800


def test_csrf_token_is_bound_to_session(monkeypatch):
    first, token1 = admin_client(monkeypatch)
    second, _ = admin_client(monkeypatch)
    headers={"X-CSRF-Token":token1,"Origin":"http://localhost:5173"}
    assert first.post("/api/buildings", json={"name":"x","address":"y","latitude":0,"longitude":0}, headers=headers).status_code == 401
    assert second.post("/api/buildings", json={"name":"x","address":"y","latitude":0,"longitude":0}, headers=headers).status_code == 403


def test_bad_hash_is_generic(monkeypatch):
    monkeypatch.setenv("ADMIN_PASSWORD_HASH", "not-a-hash-secret")
    r = client.post("/api/auth/login", json={"password":"x"}, headers={"Origin":"http://localhost:5173"})
    assert r.status_code == 503
    assert "not-a-hash-secret" not in r.text


def test_argon2i_hash_is_rejected(monkeypatch):
    from argon2 import PasswordHasher, Type
    monkeypatch.setenv("ADMIN_PASSWORD_HASH", PasswordHasher(type=Type.I).hash("test-password-only"))
    r = client.post("/api/auth/login", json={"password":"test-password-only"}, headers={"Origin":"http://localhost:5173"})
    assert r.status_code == 503
    assert "argon2i" not in r.text.lower()


def test_secure_cookie_when_https_enabled(monkeypatch):
    from argon2 import PasswordHasher
    import app.main as api
    monkeypatch.setenv("ADMIN_PASSWORD_HASH", PasswordHasher().hash("test-password-only"))
    monkeypatch.setattr(api, "COOKIE_SECURE", True)
    response = TestClient(app).post("/api/auth/login", json={"password":"test-password-only"}, headers={"Origin":"http://localhost:5173"})
    assert response.status_code == 200
    assert "secure" in response.headers["set-cookie"].lower()


def test_login_and_csrf_recovery_stores_only_hash(monkeypatch):
    c, login_token = admin_client(monkeypatch)
    recovered = c.get("/api/auth/csrf")
    assert recovered.status_code == 200
    assert recovered.headers["cache-control"] == "no-store"
    token = recovered.json()["csrf_token"]
    sid = c.cookies.get("casanova_session")
    assert token and token != login_token
    with SessionLocal() as db:
        record = db.get(AdminSession, sid)
        assert record is not None
        assert record.csrf_hash == hashlib.sha256(token.encode()).hexdigest()
        assert record.csrf_hash != token
        assert token not in repr(record.__dict__)


def test_csrf_recovery_after_restoring_session(monkeypatch):
    c, _ = admin_client(monkeypatch)
    sid = c.cookies.get("casanova_session")
    restored = TestClient(app)
    restored.cookies.set("casanova_session", sid)
    response = restored.get("/api/auth/csrf")
    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store"
    assert len(response.json()["csrf_token"]) >= 32


def test_recovered_csrf_token_allows_admin_write(monkeypatch):
    c, _ = admin_client(monkeypatch)
    token = c.get("/api/auth/csrf").json()["csrf_token"]
    response = c.post("/api/buildings", json={"name":"Casa","address":"Av. Uno","latitude":0,"longitude":0}, headers={"Origin":"http://localhost:5173","X-CSRF-Token":token})
    assert response.status_code == 201


def test_previous_csrf_token_rejected_after_rotation(monkeypatch):
    c, old_token = admin_client(monkeypatch)
    new_token = c.get("/api/auth/csrf").json()["csrf_token"]
    headers={"Origin":"http://localhost:5173","X-CSRF-Token":old_token}
    body={"name":"Casa","address":"Av. Uno","latitude":0,"longitude":0}
    assert c.post("/api/buildings", json=body, headers=headers).status_code == 403
    assert c.post("/api/buildings", json=body, headers={**headers,"X-CSRF-Token":new_token}).status_code == 201


def test_incorrect_csrf_token_rejected(monkeypatch):
    c, _ = admin_client(monkeypatch)
    response = c.post("/api/buildings", json={"name":"Casa","address":"Av. Uno","latitude":0,"longitude":0}, headers={"Origin":"http://localhost:5173","X-CSRF-Token":"incorrect-token"})
    assert response.status_code == 403


def test_csrf_token_from_another_session_rejected(monkeypatch):
    c, token = admin_client(monkeypatch)
    sid = secrets.token_urlsafe(48)
    other_token = secrets.token_urlsafe(32)
    now = utc_now()
    with SessionLocal() as db:
        db.add(AdminSession(id=sid,csrf_hash=hashlib.sha256(other_token.encode()).hexdigest(),created_at=now,expires_at=now+timedelta(minutes=30),revoked=False))
        db.commit()
    other = TestClient(app)
    other.cookies.set("casanova_session",sid)
    response = other.post("/api/buildings",json={"name":"Casa","address":"Av. Uno","latitude":0,"longitude":0},headers={"Origin":"http://localhost:5173","X-CSRF-Token":token})
    assert response.status_code == 403


@pytest.mark.parametrize("state", ["expired", "revoked"])
def test_expired_or_revoked_session_cannot_recover_csrf(monkeypatch, state):
    c, _ = admin_client(monkeypatch)
    sid = c.cookies.get("casanova_session")
    with SessionLocal() as db:
        record = db.get(AdminSession,sid)
        if state == "expired": record.expires_at = utc_now()-timedelta(seconds=1)
        else: record.revoked = True
        db.commit()
    assert c.get("/api/auth/csrf").status_code == 401


def test_logout_revokes_persisted_session(monkeypatch):
    c, token = admin_client(monkeypatch)
    sid = c.cookies.get("casanova_session")
    response = c.post("/api/auth/logout",headers={"Origin":"http://localhost:5173","X-CSRF-Token":token})
    assert response.status_code == 200
    with SessionLocal() as db:
        assert db.get(AdminSession,sid).revoked is True
    assert c.get("/api/auth/csrf").status_code == 401
