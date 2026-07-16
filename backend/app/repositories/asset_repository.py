import uuid

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.asset import Asset, AssetCriticality, AssetStatus


class AssetRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, asset_id: uuid.UUID, organization_id: uuid.UUID) -> Asset | None:
        return self.db.scalar(
            select(Asset).where(
                Asset.id == asset_id,
                Asset.organization_id == organization_id,
                Asset.deleted_at.is_(None),
            )
        )

    def get_by_code(self, code: str, organization_id: uuid.UUID) -> Asset | None:
        return self.db.scalar(
            select(Asset).where(
                Asset.asset_code == code,
                Asset.organization_id == organization_id,
                Asset.deleted_at.is_(None),
            )
        )

    def list(
        self,
        organization_id: uuid.UUID,
        *,
        page: int,
        page_size: int,
        search: str | None = None,
        status: AssetStatus | None = None,
        criticality: AssetCriticality | None = None,
    ) -> tuple[list[Asset], int]:
        filters = [Asset.organization_id == organization_id, Asset.deleted_at.is_(None)]
        if search:
            term = f"%{search.strip()}%"
            filters.append(or_(Asset.name.ilike(term), Asset.asset_code.ilike(term), Asset.asset_type.ilike(term)))
        if status:
            filters.append(Asset.status == status)
        if criticality:
            filters.append(Asset.criticality == criticality)

        total = self.db.scalar(select(func.count()).select_from(Asset).where(*filters)) or 0
        items = list(
            self.db.scalars(
                select(Asset)
                .where(*filters)
                .order_by(Asset.name, Asset.id)
                .offset((page - 1) * page_size)
                .limit(page_size)
            )
        )
        return items, total
