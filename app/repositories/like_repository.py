from sqlalchemy.orm import Session
from app.models.post_like import PostLike

class LikeRepository:

    @staticmethod
    def get_like(db: Session, user_id: int, post_id: int):
        return db.query(PostLike).filter(
            PostLike.user_id == user_id,
            PostLike.post_id == post_id
        ).first()

    @staticmethod
    def like(db: Session, user_id: int, post_id: int):
        like = PostLike(user_id=user_id, post_id=post_id)
        db.add(like)
        db.commit()
        return like

    @staticmethod
    def unlike(db: Session, user_id: int, post_id: int):
        db.query(PostLike).filter(
            PostLike.user_id == user_id,
            PostLike.post_id == post_id
        ).delete()
        db.commit()

    @staticmethod
    def count_likes(db: Session, post_id: int) -> int:
        return db.query(PostLike).filter(
            PostLike.post_id == post_id
        ).count()
