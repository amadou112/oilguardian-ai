"""Seed a development database with the canonical roles, a demo organization,
and a System Administrator user. Safe to re-run; skips records that already exist.

Usage (from backend/):
    python scripts/seed_database.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.database import SessionLocal
from app.core.rbac import ALL_ROLES, SYSTEM_ADMINISTRATOR
from app.core.security import hash_password
from app.models.organization import Organization
from app.models.role import Role
from app.models.user import User

DEMO_ORG_NAME = "OilGuardian Demo Operations"
DEMO_ORG_SLUG = "oilguardian-demo"
DEMO_ADMIN_EMAIL = "admin@oilguardian.demo"
DEMO_ADMIN_PASSWORD = "ChangeMe123!"


def seed() -> None:
    db = SessionLocal()
    try:
        roles_by_name = {}
        for role_name in ALL_ROLES:
            role = db.query(Role).filter(Role.name == role_name).one_or_none()
            if role is None:
                role = Role(name=role_name, is_system_role=True)
                db.add(role)
                db.flush()
            roles_by_name[role_name] = role

        org = db.query(Organization).filter(Organization.slug == DEMO_ORG_SLUG).one_or_none()
        if org is None:
            org = Organization(name=DEMO_ORG_NAME, slug=DEMO_ORG_SLUG)
            db.add(org)
            db.flush()

        admin = db.query(User).filter(User.email == DEMO_ADMIN_EMAIL).one_or_none()
        if admin is None:
            admin = User(
                email=DEMO_ADMIN_EMAIL,
                hashed_password=hash_password(DEMO_ADMIN_PASSWORD),
                full_name="OilGuardian Admin",
                organization_id=org.id,
                is_superuser=True,
                roles=[roles_by_name[SYSTEM_ADMINISTRATOR]],
            )
            db.add(admin)

        db.commit()
        print(f"Seeded {len(ALL_ROLES)} roles, organization '{DEMO_ORG_NAME}', "
              f"and admin user '{DEMO_ADMIN_EMAIL}' (password: {DEMO_ADMIN_PASSWORD}).")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
