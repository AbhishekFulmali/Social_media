from sqlalchemy.orm import Session
from app.models.follow import Follow

class FollowRepository:

    @staticmethod
    def is_following(db: Session, follower_id: int, following_id: int) -> bool:
        return db.query(Follow).filter(
            Follow.follower_id == follower_id,
            Follow.following_id == following_id
        ).first() is not None

    @staticmethod
    def create(db: Session, follower_id: int, following_id: int):
        follow = Follow(
            follower_id=follower_id,
            following_id=following_id
        )
        db.add(follow)
        db.commit()
        return follow

    @staticmethod
    def delete(db: Session, follower_id: int, following_id: int):
        db.query(Follow).filter(
            Follow.follower_id == follower_id,
            Follow.following_id == following_id
        ).delete()
        db.commit()
