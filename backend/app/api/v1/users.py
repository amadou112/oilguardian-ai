from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.rbac import SYSTEM_ADMINISTRATOR
from app.models.user import User
from app.schemas.user import UserRead
from app.security.dependencies import get_current_user, require_roles

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserRead)
def read_current_user(current_user: User = Depends(get_current_user)) -> UserRead:
    return current_user


@router.get("", response_model=list[UserRead], dependencies=[Depends(require_roles(SYSTEM_ADMINISTRATOR))])
def list_users(
    current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[UserRead]:
    stmt_users = (
        db.query(User)
        .filter(User.organization_id == current_user.organization_id, User.deleted_at.is_(None))
        .all()
    )
    return stmt_users
