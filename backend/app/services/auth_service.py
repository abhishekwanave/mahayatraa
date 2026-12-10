"""Authentication service: registration, login, and 2 demo account seeding."""

import os
from pathlib import Path
import uuid
from fastapi import HTTPException, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.config import settings
from app.core.security import create_access_token, hash_password, verify_password
from app.models.user import User
from app.schemas.auth import RegisterRequest

DEMO_ACCOUNT_SPECS = [
    {
        "id": "usr-demo-admin",
        "email": "admin@mahayatra.com",
        "username": "admin",
        "full_name": "MahaYatra Admin",
        "role": "admin",
        "password": os.environ.get("MAHAYATRA_DEMO_ADMIN_PASSWORD", "Admin2026"),
    },
    {
        "id": "usr-demo-user",
        "email": "user@mahayatra.com",
        "username": "user",
        "full_name": "MahaYatra User",
        "role": "user",
        "password": os.environ.get("MAHAYATRA_DEMO_USER_PASSWORD", "User2026"),
    },
]


def get_user_by_identifier(db: Session, identifier: str) -> User | None:
    ident = identifier.strip().lower()
    return (
        db.query(User)
        .filter(or_(User.email == ident, User.username == ident))
        .first()
    )


def register_user(db: Session, payload: RegisterRequest) -> User:
    email = payload.email.strip().lower()
    username = payload.username.strip().lower()

    if "@" not in email or "." not in email.split("@")[-1]:
        raise HTTPException(status_code=400, detail="Please enter a valid email address.")

    existing = db.query(User).filter(or_(User.email == email, User.username == username)).first()
    if existing:
        if existing.email == email:
            raise HTTPException(status_code=409, detail="An account with this email already exists.")
        raise HTTPException(status_code=409, detail="This username is already taken.")

    user = User(
        id=f"usr-{uuid.uuid4().hex[:12]}",
        email=email,
        username=username,
        full_name=payload.full_name.strip(),
        password_hash=hash_password(payload.password),
        role="user",
        is_active=True,
        is_demo=False,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, identifier: str, password: str) -> User:
    user = get_user_by_identifier(db, identifier)
    if not user or not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email/username or password.",
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This user account is inactive.",
        )
    return user


def issue_token_for_user(user: User) -> dict:
    token = create_access_token(
        subject=user.id,
        role=user.role,
        extra_claims={"email": user.email, "username": user.username},
    )
    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_in": settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        "user": user,
    }


def seed_demo_accounts(db: Session, force_reset: bool = False) -> list[dict[str, str]]:
    """Seed exactly 2 local demo accounts (1 admin + 1 user) with Argon2-hashed passwords.
    Idempotent: reconciles existing demo accounts without duplicating or deleting unrelated users.
    Plaintext credentials are written ONLY to gitignored docs/DEMO_ACCOUNT_CREDENTIALS.txt.
    """
    creds_path = Path(settings.BASE_DIR).parent / "docs" / "DEMO_ACCOUNT_CREDENTIALS.txt"
    allowed_ids = {spec["id"] for spec in DEMO_ACCOUNT_SPECS}
    allowed_emails = {spec["email"] for spec in DEMO_ACCOUNT_SPECS}

    # Remove any legacy demo accounts that are not part of the 2-account specification
    legacy_demos = (
        db.query(User)
        .filter(User.is_demo.is_(True), ~User.id.in_(allowed_ids))
        .all()
    )
    removed_any = False
    for legacy in legacy_demos:
        if legacy.email not in allowed_emails:
            db.delete(legacy)
            removed_any = True
    if removed_any:
        db.flush()

    updated_or_created: list[dict[str, str]] = []
    changed = removed_any

    for spec in DEMO_ACCOUNT_SPECS:
        raw_password = spec["password"]
        existing = (
            db.query(User)
            .filter(
                or_(
                    User.id == spec["id"],
                    User.email == spec["email"],
                    User.username == spec["username"],
                )
            )
            .first()
        )

        if existing:
            needs_pw_update = force_reset or not verify_password(raw_password, existing.password_hash)
            needs_meta_update = (
                existing.email != spec["email"]
                or existing.username != spec["username"]
                or existing.full_name != spec["full_name"]
                or existing.role != spec["role"]
                or not existing.is_active
                or not existing.is_demo
            )
            if needs_pw_update or needs_meta_update:
                existing.email = spec["email"]
                existing.username = spec["username"]
                existing.full_name = spec["full_name"]
                existing.role = spec["role"]
                existing.is_active = True
                existing.is_demo = True
                if needs_pw_update:
                    existing.password_hash = hash_password(raw_password)
                changed = True
                updated_or_created.append(spec)
        else:
            db.add(
                User(
                    id=spec["id"],
                    email=spec["email"],
                    username=spec["username"],
                    full_name=spec["full_name"],
                    password_hash=hash_password(raw_password),
                    role=spec["role"],
                    is_active=True,
                    is_demo=True,
                )
            )
            changed = True
            updated_or_created.append(spec)

    if changed:
        db.commit()

    if updated_or_created or not creds_path.exists():
        creds_path.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            "MahaYatra Local Development Demo Account Credentials",
            "====================================================",
            "NOTE: This file is gitignored. Passwords are stored ONLY as Argon2id hashes in mahayatra.db.",
            "",
        ]
        for item in DEMO_ACCOUNT_SPECS:
            lines.extend(
                [
                    f"Role     : {item['role']}",
                    f"Name     : {item['full_name']}",
                    f"Email    : {item['email']}",
                    f"Username : {item['username']}",
                    f"Password : {item['password']}",
                    "-" * 52,
                ]
            )
        creds_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return updated_or_created
