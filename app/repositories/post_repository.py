from sqlalchemy.orm import Session
from app.models.post import Post

class PostRepository:

    @staticmethod
    def create(
        db: Session,
        user_id: int,
        content: str,
        image_url: str | None = None
    ) -> Post:
        post = Post(
            user_id=user_id,
            content=content,
            image_url=image_url
        )
        db.add(post)
        db.commit()
        db.refresh(post)
        return post

    @staticmethod
    def get_all(db: Session):
        return db.query(Post).order_by(Post.created_at.desc()).all()

    @staticmethod
    def get_by_user(db: Session, user_id: int):
        return (
            db.query(Post)
            .filter(Post.user_id == user_id)
            .order_by(Post.created_at.desc())
            .all()
        )
    
    def update_content(db: Session, post_id: int, new_content: str):

        post = db.query(Post).filter(Post.id == post_id).first()
        if post:
            post.content = new_content
            db.commit()
            db.refresh(post)
        return post


    def delete(db: Session, post_id: int):

        post = db.query(Post).filter(Post.id == post_id).first()
        if post:
            db.delete(post)
            db.commit()
        return post   

    @staticmethod
    def get_by_id(db: Session, post_id: int):
        return db.query(Post).filter(Post.id == post_id).first()   