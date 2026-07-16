import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.rbac import FIELD_ENGINEER, MAINTENANCE_ENGINEER, OPERATIONS_MANAGER, SYSTEM_ADMINISTRATOR
from app.models.asset import Asset, AssetCriticality, AssetStatus
from app.models.user import User
from app.repositories.asset_repository import AssetRepository
from app.schemas.asset import AssetCreate, AssetList, AssetRead, AssetUpdate
from app.security.dependencies import get_current_user, require_roles
from app.services.audit_service import AuditService

router = APIRouter(prefix="/assets", tags=["assets"])
ASSET_EDITORS = (SYSTEM_ADMINISTRATOR, OPERATIONS_MANAGER, FIELD_ENGINEER, MAINTENANCE_ENGINEER)


@router.get("", response_model=AssetList)
def list_assets(
    page: int = Query(1, ge=1),
    page_size: int = Query(25, ge=1, le=100),
    search: str | None = Query(None, max_length=100),
    asset_status: AssetStatus | None = Query(None, alias="status"),
    criticality: AssetCriticality | None = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AssetList:
    items, total = AssetRepository(db).list(
        current_user.organization_id,
        page=page,
        page_size=page_size,
        search=search,
        status=asset_status,
        criticality=criticality,
    )
    return AssetList(items=items, total=total, page=page, page_size=page_size)


@router.get("/{asset_id}", response_model=AssetRead)
def get_asset(asset_id: uuid.UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Asset:
    asset = AssetRepository(db).get(asset_id, current_user.organization_id)
    if asset is None:
        raise HTTPException(status_code=404, detail="Asset not found")
    return asset


@router.post("", response_model=AssetRead, status_code=status.HTTP_201_CREATED)
def create_asset(
    payload: AssetCreate,
    request: Request,
    current_user: User = Depends(require_roles(*ASSET_EDITORS)),
    db: Session = Depends(get_db),
) -> Asset:
    repository = AssetRepository(db)
    if repository.get_by_code(payload.asset_code, current_user.organization_id):
        raise HTTPException(status_code=409, detail="Asset code already exists")
    asset = Asset(**payload.model_dump(), organization_id=current_user.organization_id, created_by=current_user.id, updated_by=current_user.id)
    db.add(asset)
    db.flush()
    AuditService(db).record(organization_id=current_user.organization_id, actor_id=current_user.id, action="asset.created", resource_type="asset", resource_id=asset.id, request_id=getattr(request.state, "request_id", None))
    db.commit()
    db.refresh(asset)
    return asset


@router.patch("/{asset_id}", response_model=AssetRead)
def update_asset(
    asset_id: uuid.UUID,
    payload: AssetUpdate,
    request: Request,
    current_user: User = Depends(require_roles(*ASSET_EDITORS)),
    db: Session = Depends(get_db),
) -> Asset:
    asset = AssetRepository(db).get(asset_id, current_user.organization_id)
    if asset is None:
        raise HTTPException(status_code=404, detail="Asset not found")
    changes = payload.model_dump(exclude_unset=True)
    for field, value in changes.items():
        setattr(asset, field, value)
    asset.updated_by = current_user.id
    AuditService(db).record(organization_id=current_user.organization_id, actor_id=current_user.id, action="asset.updated", resource_type="asset", resource_id=asset.id, request_id=getattr(request.state, "request_id", None), metadata={"fields": sorted(changes)})
    db.commit()
    db.refresh(asset)
    return asset


@router.delete("/{asset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_asset(
    asset_id: uuid.UUID,
    request: Request,
    current_user: User = Depends(require_roles(SYSTEM_ADMINISTRATOR, OPERATIONS_MANAGER)),
    db: Session = Depends(get_db),
) -> Response:
    asset = AssetRepository(db).get(asset_id, current_user.organization_id)
    if asset is None:
        raise HTTPException(status_code=404, detail="Asset not found")
    asset.deleted_at = datetime.now(timezone.utc)
    asset.updated_by = current_user.id
    AuditService(db).record(organization_id=current_user.organization_id, actor_id=current_user.id, action="asset.deleted", resource_type="asset", resource_id=asset.id, request_id=getattr(request.state, "request_id", None))
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
