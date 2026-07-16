from sqlalchemy.orm import Session

from app.core.security import create_token, hash_password, verify_password
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import TokenResponse
from app.schemas.user import UserCreate


class AuthenticationError(Exception):
    pass


class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.users = UserRepository(db)

    def register(self, payload: UserCreate) -> User:
        if self.users.get_by_email(payload.email):
            raise ValueError("A user with this email already exists")

        user = User(
            email=payload.email,
            hashed_password=hash_password(payload.password),
            full_name=payload.full_name,
            organization_id=payload.organization_id,
            roles=self.users.get_roles_by_names(payload.role_names),
        )
        return self.users.create(user)

    def authenticate(self, email: str, password: str) -> User:
        user = self.users.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise AuthenticationError("Invalid email or password")
        if not user.is_active:
            raise AuthenticationError("User account is inactive")
        return user

    def issue_tokens(self, user: User) -> TokenResponse:
        claims = {"org": str(user.organization_id), "roles": [r.name for r in user.roles]}
        return TokenResponse(
            access_token=create_token(str(user.id), "access", claims),
            refresh_token=create_token(str(user.id), "refresh"),
        )
