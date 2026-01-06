from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.post import Post
from app.models.user import UserModel
from app.repositories.comment_repository import CommentRepository
from app.services.notification_service import NotificationService

class CommentService:

    @staticmethod
    def add_comment(
        db: Session,
        current_user: UserModel,
        post_id: int,
        content: str
    ):
        post = db.query(Post).filter(Post.id == post_id).first()
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")

        comment = CommentRepository.create(
            db=db,
            post_id=post_id,
            user_id=current_user.id,
            content=content
        )

        # notify post owner (avoid self-notification)
        if post.user_id != current_user.id:
            NotificationService.notify(
                db,
                user_id=post.user_id,
                message=f"{current_user.username} commented on your post"
            )

        return comment

    @staticmethod
    def list_comments(db: Session, post_id: int):
        return CommentRepository.get_by_post(db, post_id)

    @staticmethod
    def delete_comment(
        db: Session,
        current_user: UserModel,
        comment_id: int
    ):
        comment = CommentRepository.get_by_id(db, comment_id)
        if not comment:
            raise HTTPException(status_code=404, detail="Comment not found")

        if comment.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not allowed"
            )

        CommentRepository.delete(db, comment)
        return {"message": "Comment deleted"}
