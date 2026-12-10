"""End-to-end authentication, Argon2 hashing, JWT, RBAC, and protected route tests."""

import asyncio
import sys
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import httpx
from app.database import SessionLocal
from app.main import app
from app.models import User
from app.services.seed_service import seed_reference_data


def _run_async(coro):
    return asyncio.run(coro)


def _client() -> httpx.AsyncClient:
    return httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    )


def test_demo_accounts_seeded_with_argon2_hashes():
    db = SessionLocal()
    try:
        seed_reference_data(db)
        demo_users = db.query(User).filter(User.is_demo.is_(True)).all()
        assert len(demo_users) == 2
        by_email = {u.email: u for u in demo_users}
        assert set(by_email.keys()) == {"admin@mahayatra.com", "user@mahayatra.com"}
        assert by_email["admin@mahayatra.com"].role == "admin"
        assert by_email["user@mahayatra.com"].role == "user"
        for u in demo_users:
            assert u.password_hash.startswith("$argon2id$")
    finally:
        db.close()

    async def _check():
        async with _client() as client:
            # Demo accounts endpoint must NOT be publicly exposed
            resp = await client.get("/api/auth/demo-accounts")
            assert resp.status_code == 404

            # Admin login succeeds and sets HttpOnly cookie
            admin_login = await client.post(
                "/api/auth/login",
                json={"identifier": "admin@mahayatra.com", "password": "Admin2026"},
            )
            assert admin_login.status_code == 200
            admin_data = admin_login.json()
            assert admin_data["user"]["role"] == "admin"
            assert admin_data["user"]["email"] == "admin@mahayatra.com"
            assert "mahayatra_access_token" in admin_login.cookies

            # Admin can access admin-only /api/auth/users
            users_ok = await client.get(
                "/api/auth/users",
                headers={"Authorization": f"Bearer {admin_data['access_token']}"},
            )
            assert users_ok.status_code == 200

            # User login succeeds with User2026
            user_login = await client.post(
                "/api/auth/login",
                json={"identifier": "user@mahayatra.com", "password": "User2026"},
            )
            assert user_login.status_code == 200
            user_data = user_login.json()
            assert user_data["user"]["role"] == "user"
            assert user_data["user"]["email"] == "user@mahayatra.com"

            # Regular user is forbidden from admin-only /api/auth/users
            users_forbidden = await client.get(
                "/api/auth/users",
                headers={"Authorization": f"Bearer {user_data['access_token']}"},
            )
            assert users_forbidden.status_code == 403

            # Invalid password is rejected
            bad_login = await client.post(
                "/api/auth/login",
                json={"identifier": "admin@mahayatra.com", "password": "WrongPassword"},
            )
            assert bad_login.status_code == 401

    _run_async(_check())


def test_register_login_me_and_protected_trip_isolation():
    db = SessionLocal()
    try:
        seed_reference_data(db)
    finally:
        db.close()

    unique = uuid.uuid4().hex[:8]
    user1_email = f"testuser1_{unique}@example.com"
    user1_name = f"testuser1_{unique}"
    user2_email = f"testuser2_{unique}@example.com"
    user2_name = f"testuser2_{unique}"
    password = "StrongPass#2026!"

    async def _check():
        async with _client() as client:
            # 1. Unauthenticated access to protected endpoints fails with 401
            assert (await client.get("/api/auth/me")).status_code == 401
            assert (await client.get("/api/trips")).status_code == 401
            assert (await client.get("/api/calendar/events")).status_code == 401

            # Public discovery remains open
            assert (await client.get("/api/health")).status_code == 200
            assert (await client.get("/api/destinations")).status_code == 200

            # 2. Register user 1 & user 2
            r1 = await client.post(
                "/api/auth/register",
                json={
                    "email": user1_email,
                    "username": user1_name,
                    "full_name": "Test User One",
                    "password": password,
                },
            )
            assert r1.status_code == 201
            token1 = r1.json()["access_token"]
            assert r1.json()["user"]["role"] == "user"

            dup = await client.post(
                "/api/auth/register",
                json={
                    "email": user1_email,
                    "username": f"other_{unique}",
                    "full_name": "Duplicate",
                    "password": password,
                },
            )
            assert dup.status_code == 409

            r2 = await client.post(
                "/api/auth/register",
                json={
                    "email": user2_email,
                    "username": user2_name,
                    "full_name": "Test User Two",
                    "password": password,
                },
            )
            assert r2.status_code == 201
            token2 = r2.json()["access_token"]

            # 3. Login with username and wrong password
            bad_login = await client.post(
                "/api/auth/login", json={"identifier": user1_name, "password": "WrongPassword"}
            )
            assert bad_login.status_code == 401

            good_login = await client.post(
                "/api/auth/login", json={"identifier": user1_name, "password": password}
            )
            assert good_login.status_code == 200
            assert good_login.json()["user"]["email"] == user1_email

            # 4. /api/auth/me and /api/auth/users RBAC
            me = await client.get("/api/auth/me", headers={"Authorization": f"Bearer {token1}"})
            assert me.status_code == 200
            assert me.json()["username"] == user1_name

            users_forbidden = await client.get("/api/auth/users", headers={"Authorization": f"Bearer {token1}"})
            assert users_forbidden.status_code == 403

            # 5. User 1 creates a trip; User 2 cannot access or delete it
            create_trip = await client.post(
                "/api/trips",
                headers={"Authorization": f"Bearer {token1}"},
                json={
                    "title": "Auth Isolation Test Trip",
                    "starting_location": "Pune, Maharashtra",
                    "destination_ids": ["dest-ajanta-caves"],
                    "start_date": "2026-12-20",
                    "duration_days": 2,
                    "travellers_count": 2,
                    "travel_mode": "train",
                    "preference_tier": "standard",
                    "interests": ["heritage"],
                    "available_budget_inr": 15000,
                },
            )
            assert create_trip.status_code == 201
            trip_id = create_trip.json()["id"]

            try:
                assert (
                    await client.get(f"/api/trips/{trip_id}", headers={"Authorization": f"Bearer {token2}"})
                ).status_code == 403
                assert (
                    await client.delete(f"/api/trips/{trip_id}", headers={"Authorization": f"Bearer {token2}"})
                ).status_code == 403
                assert (
                    await client.get(f"/api/trips/{trip_id}", headers={"Authorization": f"Bearer {token1}"})
                ).status_code == 200
                pdf_res = await client.get(
                    f"/api/reports/trip/{trip_id}/pdf",
                    headers={"Authorization": f"Bearer {token1}"},
                )
                assert pdf_res.status_code == 200
                assert pdf_res.content[:4] == b"%PDF"
            finally:
                await client.delete(f"/api/trips/{trip_id}", headers={"Authorization": f"Bearer {token1}"})

    try:
        _run_async(_check())
    finally:
        db = SessionLocal()
        try:
            for uname in (user1_name, user2_name):
                u = db.query(User).filter(User.username == uname).first()
                if u:
                    db.delete(u)
            db.commit()
        finally:
            db.close()
