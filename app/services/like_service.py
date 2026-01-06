from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.services.notification_service import NotificationService

from app.models.post import Post
from app.models.user import UserModel
from app.repositories.like_repository import LikeRepository

class LikeService:

   @staticmethod
   def toggle_like(
        db: Session,
        current_user: UserModel,
        post_id: int
    ):
        post = db.query(Post).filter(Post.id == post_id).first()

        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Post not found"
            )

        existing_like = LikeRepository.get_like(
            db, current_user.id, post_id
        )

        # 🔴 UNLIKE
        if existing_like:
            LikeRepository.unlike(db, current_user.id, post_id)
            return {
                "message": "Post unliked",
                "liked": False
            }

        # 🟢 LIKE
        LikeRepository.like(db, current_user.id, post_id)

        # 🔔 notify only if not own post
        if post.user_id != current_user.id:
            NotificationService.notify(
                db=db,
                user_id=post.user_id,
                message=f"{current_user.username} liked your post"
            )

        return {
            "message": "Post liked",
            "liked": True
        }
