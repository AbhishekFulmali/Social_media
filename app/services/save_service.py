from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.post import Post
from app.models.user import UserModel
from app.repositories.save_repository import SaveRepository

class SaveService:

    @staticmethod
    def toggle_save(db: Session, current_user: UserModel, post_id: int):
        post = db.query(Post).filter(Post.id == post_id).first()
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")

        if SaveRepository.is_saved(db, current_user.id, post_id):
            SaveRepository.unsave(db, current_user.id, post_id)
            return {"message": "Post unsaved", "saved": False}

        SaveRepository.save(db, current_user.id, post_id)
        return {"message": "Post saved", "saved": True}
