import uuid

from sqlalchemy.orm import Session

from app.models.activity_log import ActivityLog


class AuditService:
    def __init__(self, db: Session):
        self.db = db

    def record(
        self,
        *,
        organization_id: uuid.UUID,
        actor_id: uuid.UUID | None,
        action: str,
        resource_type: str,
        resource_id: uuid.UUID | None = None,
        request_id: str | None = None,
        metadata: dict | None = None,
    ) -> ActivityLog:
        entry = ActivityLog(
            organization_id=organization_id,
            actor_id=actor_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            request_id=request_id,
            metadata_json=metadata,
        )
        self.db.add(entry)
        self.db.flush()
        return entry
