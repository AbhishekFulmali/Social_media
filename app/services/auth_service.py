from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import UserModel

class AuthService:
    def __init__(self):
        self.repo = UserRepository()

    def register(self, db: Session, username: str, email: str, password: str):
        hashed = hash_password(password)
        user = UserModel(username=username, email=email, hashed_password=hashed)
        return self.repo.create(db, user)

    def login(self, db: Session, username: str, password: str):
        user = self.repo.get_by_username(db, username)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return create_access_token({"sub": user.username})


