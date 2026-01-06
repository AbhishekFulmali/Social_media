from sqlalchemy.orm import Session
from app.models.saved_post import SavedPost

class SaveRepository:

    @staticmethod
    def is_saved(db: Session, user_id: int, post_id: int) -> bool:
        return db.query(SavedPost).filter(
            SavedPost.user_id == user_id,
            SavedPost.post_id == post_id
        ).first() is not None

    @staticmethod
    def save(db: Session, user_id: int, post_id: int):
        saved = SavedPost(user_id=user_id, post_id=post_id)
        db.add(saved)
        db.commit()

    @staticmethod
    def unsave(db: Session, user_id: int, post_id: int):
        db.query(SavedPost).filter(
            SavedPost.user_id == user_id,
            SavedPost.post_id == post_id
        ).delete()
        db.commit()
