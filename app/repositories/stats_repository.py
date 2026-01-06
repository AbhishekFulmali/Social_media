from sqlalchemy.orm import Session
from app.models.post import Post
from app.models.follow import Follow
from app.models.post_like import PostLike

class StatsRepository:

    @staticmethod
    def posts_count(db: Session, user_id: int) -> int:
        return db.query(Post).filter(Post.user_id == user_id).count()

    @staticmethod
    def followers_count(db: Session, user_id: int) -> int:
        return db.query(Follow).filter(
            Follow.following_id == user_id
        ).count()

    @staticmethod
    def following_count(db: Session, user_id: int) -> int:
        return db.query(Follow).filter(
            Follow.follower_id == user_id
        ).count()

    @staticmethod
    def likes_count(db: Session, user_id: int) -> int:
        return (
            db.query(PostLike)
            .join(Post, Post.id == PostLike.post_id)
            .filter(Post.user_id == user_id)
            .count()
        )
