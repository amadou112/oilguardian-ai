"""Initial identity, audit, and asset-management schema.

Revision ID: 0001_initial
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

uuid_type = postgresql.UUID(as_uuid=True)


def audit_columns(organization_scoped: bool = False):
    columns = [
        sa.Column("id", uuid_type, primary_key=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("created_by", uuid_type, nullable=True),
        sa.Column("updated_by", uuid_type, nullable=True),
    ]
    if organization_scoped:
        columns.append(sa.Column("organization_id", uuid_type, sa.ForeignKey("organizations.id"), nullable=False))
    return columns


def upgrade() -> None:
    op.create_table(
        "organizations",
        *audit_columns(),
        sa.Column("name", sa.String(255), nullable=False, unique=True),
        sa.Column("slug", sa.String(255), nullable=False, unique=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
    )
    op.create_table(
        "roles",
        *audit_columns(),
        sa.Column("name", sa.String(100), nullable=False, unique=True),
        sa.Column("description", sa.String(500)),
        sa.Column("is_system_role", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table(
        "permissions",
        *audit_columns(),
        sa.Column("code", sa.String(150), nullable=False, unique=True),
        sa.Column("description", sa.String(500)),
        sa.Column("resource", sa.String(100), nullable=False),
        sa.Column("action", sa.String(50), nullable=False),
    )
    op.create_table(
        "users",
        *audit_columns(organization_scoped=True),
        sa.Column("email", sa.String(255), nullable=False, unique=True),
        sa.Column("hashed_password", sa.String(255), nullable=False),
        sa.Column("full_name", sa.String(255), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_superuser", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
    )
    op.create_table("role_permissions", sa.Column("role_id", uuid_type, sa.ForeignKey("roles.id"), primary_key=True), sa.Column("permission_id", uuid_type, sa.ForeignKey("permissions.id"), primary_key=True))
    op.create_table("user_roles", sa.Column("user_id", uuid_type, sa.ForeignKey("users.id"), primary_key=True), sa.Column("role_id", uuid_type, sa.ForeignKey("roles.id"), primary_key=True))
    op.create_table(
        "activity_logs",
        *audit_columns(organization_scoped=True),
        sa.Column("actor_id", uuid_type),
        sa.Column("action", sa.String(150), nullable=False),
        sa.Column("resource_type", sa.String(100), nullable=False),
        sa.Column("resource_id", uuid_type),
        sa.Column("request_id", sa.String(100)),
        sa.Column("metadata_json", sa.JSON()),
    )
    op.create_table(
        "assets",
        *audit_columns(organization_scoped=True),
        sa.Column("asset_code", sa.String(80), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("asset_type", sa.String(100), nullable=False),
        sa.Column("location", sa.String(255), nullable=False),
        sa.Column("facility_name", sa.String(255)),
        sa.Column("manufacturer", sa.String(255)),
        sa.Column("model", sa.String(255)),
        sa.Column("installation_date", sa.Date()),
        sa.Column("status", sa.String(14), nullable=False, server_default="operational"),
        sa.Column("criticality", sa.String(8), nullable=False, server_default="medium"),
        sa.Column("health_score", sa.Float(), nullable=False, server_default="100"),
        sa.Column("risk_score", sa.Float(), nullable=False, server_default="0"),
        sa.Column("last_inspection_date", sa.Date()),
        sa.Column("next_inspection_date", sa.Date()),
        sa.Column("ai_recommendation", sa.Text()),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        sa.CheckConstraint("health_score >= 0 AND health_score <= 100", name="ck_assets_health_score"),
        sa.CheckConstraint("risk_score >= 0 AND risk_score <= 100", name="ck_assets_risk_score"),
        sa.UniqueConstraint("organization_id", "asset_code", name="uq_assets_organization_code"),
    )
    for table, columns in {
        "organizations": ["slug"],
        "users": ["organization_id", "email"],
        "permissions": ["code"],
        "activity_logs": ["organization_id", "action", "resource_type"],
        "assets": ["organization_id", "asset_code", "name", "asset_type"],
    }.items():
        for column in columns:
            op.create_index(f"ix_{table}_{column}", table, [column])


def downgrade() -> None:
    op.drop_table("assets")
    op.drop_table("activity_logs")
    op.drop_table("user_roles")
    op.drop_table("role_permissions")
    op.drop_table("users")
    op.drop_table("permissions")
    op.drop_table("roles")
    op.drop_table("organizations")
