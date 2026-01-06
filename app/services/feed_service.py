from sqlalchemy.orm import Session
from app.repositories.feed_repository import FeedRepository

class FeedService:

    @staticmethod
    def get_feed(
        db: Session,
        current_user,
        limit: int = 20,
        offset: int = 0
    ):
        return FeedRepository.get_feed(
            db=db,
            user_id=current_user.id,
            limit=limit,
            offset=offset
        )
