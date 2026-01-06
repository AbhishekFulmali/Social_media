from sqlalchemy.orm import Session
from app.models.comment import Comment

class CommentRepository:

    @staticmethod
    def create(db: Session, post_id: int, user_id: int, content: str):
        comment = Comment(post_id=post_id, user_id=user_id, content=content)
        db.add(comment)
        db.commit()
        db.refresh(comment)
        return comment

    @staticmethod
    def get_by_post(db: Session, post_id: int):
        return (
            db.query(Comment)
            .filter(Comment.post_id == post_id)
            .order_by(Comment.created_at.asc())
            .all()
        )

    @staticmethod
    def get_by_id(db: Session, comment_id: int):
        return db.query(Comment).filter(Comment.id == comment_id).first()

    @staticmethod
    def delete(db: Session, comment: Comment):
        db.delete(comment)
        db.commit()
