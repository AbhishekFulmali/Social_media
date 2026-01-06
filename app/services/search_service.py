from sqlalchemy.orm import Session
from app.repositories.search_repository import SearchRepository
from app.models.user import UserModel

class SearchService:

    @staticmethod
    def users(db: Session, current_user: UserModel, q: str, limit: int):
        return SearchRepository.search_users(
            db=db,
            current_user_id=current_user.id,
            q=q,
            limit=limit
        )

    @staticmethod
    def posts(db: Session, current_user: UserModel, q: str, limit: int):
        return SearchRepository.search_posts(
            db=db,
            current_user_id=current_user.id,
            q=q,
            limit=limit
        )
