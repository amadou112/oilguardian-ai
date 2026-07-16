import enum
from datetime import date

from sqlalchemy import CheckConstraint, Date, Enum, Float, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import BaseModel, OrganizationScopedMixin, SoftDeleteMixin


class AssetStatus(str, enum.Enum):
    OPERATIONAL = "operational"
    DEGRADED = "degraded"
    OFFLINE = "offline"
    MAINTENANCE = "maintenance"
    DECOMMISSIONED = "decommissioned"


class AssetCriticality(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Asset(BaseModel, OrganizationScopedMixin, SoftDeleteMixin):
    __tablename__ = "assets"
    __table_args__ = (
        UniqueConstraint("organization_id", "asset_code", name="uq_assets_organization_code"),
        CheckConstraint("health_score >= 0 AND health_score <= 100", name="ck_assets_health_score"),
        CheckConstraint("risk_score >= 0 AND risk_score <= 100", name="ck_assets_risk_score"),
    )

    asset_code: Mapped[str] = mapped_column(String(80), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    asset_type: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    location: Mapped[str] = mapped_column(String(255), nullable=False)
    facility_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    manufacturer: Mapped[str | None] = mapped_column(String(255), nullable=True)
    model: Mapped[str | None] = mapped_column(String(255), nullable=True)
    installation_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    status: Mapped[AssetStatus] = mapped_column(
        Enum(AssetStatus, name="asset_status", native_enum=False),
        default=AssetStatus.OPERATIONAL,
        nullable=False,
    )
    criticality: Mapped[AssetCriticality] = mapped_column(
        Enum(AssetCriticality, name="asset_criticality", native_enum=False),
        default=AssetCriticality.MEDIUM,
        nullable=False,
    )
    health_score: Mapped[float] = mapped_column(Float, default=100.0, nullable=False)
    risk_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    last_inspection_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    next_inspection_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    ai_recommendation: Mapped[str | None] = mapped_column(Text, nullable=True)
