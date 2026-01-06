from sqlalchemy.orm import Session
from app.utils.file_upload import delete_image
from app.models.user import UserModel
from app.repositories.post_repository import PostRepository
from app.models.post import Post
from app.utils.file_upload import save_image
from fastapi import UploadFile, HTTPException, status
class PostService:

    @staticmethod
    def create_post(
        db: Session,
        user_id: int,
        content: str,
        image: UploadFile | None = None
    ):
        image_path = save_image(image, "posts") if image else None

        post = PostRepository.create(
            db=db,
            user_id=user_id,
            content=content,
            image_url=image_path
        )

        # 🔑 enrich response to match PostResponseSchema
        return {
            "id": post.id,
            "user_id": post.user_id,
            "content": post.content,
            "image_url": post.image_url,
            "created_at": post.created_at,
            "likes_count": 0,
            "is_liked": False
        }


    @staticmethod
    def get_feed(db: Session):
        return PostRepository.get_all(db)

    @staticmethod
    def get_user_posts(db: Session, user_id: int):
        return PostRepository.get_by_user(db, user_id)
     
    @staticmethod
    def get_user_posts_for_viewer(

        db,
        profile_user_id: int,
        viewer: UserModel
    ):
        profile_user = db.query(UserModel).filter(
            UserModel.id == profile_user_id
        ).first()

        if not profile_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        # 🔐 Owner can always see own posts
        if profile_user.id == viewer.id:
            return PostRepository.get_by_user(db, profile_user_id)

        # 🌍 Public account → anyone logged in can see
        if not profile_user.is_private:
            return PostRepository.get_by_user(db, profile_user_id)

        # 🔒 Private account → followers only
        is_follower = db.execute(
            """
            SELECT 1 FROM followers
            WHERE follower_id = :viewer_id
            AND following_id = :profile_id
            """,
            {
                "viewer_id": viewer.id,
                "profile_id": profile_user.id
            }
        ).first()

        if not is_follower:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="This account is private"
            )

        return PostRepository.get_by_user(db, profile_user_id) 

    @staticmethod
    def update_post_content(

        db: Session,
        post_id: int,
        new_content: str
    ):
        post = PostRepository.update_content(db, post_id, new_content)
        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Post not found"
            )
        return post


    @staticmethod
    def delete_post(

        db: Session,
        post_id: int
    ):
        post = PostRepository.delete(db, post_id)
        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Post not found"
            )
        return {"message": "Post deleted successfully"}    

    @staticmethod
    def get_post_by_id(db: Session, post_id: int):
        return PostRepository.get_by_id(db, post_id)     


    @staticmethod
    def update_post_image(
        db: Session,
        post_id: int,
        current_user_id: int,
        image: UploadFile
    ):
        post = PostRepository.get_by_id(db, post_id)

        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Post not found"
            )

        if post.user_id != current_user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this post"
            )

        # 🔥 delete old image
        delete_image(post.image_url)

        # ✅ save new image
        new_image_path = save_image(image, "posts")
        post.image_url = new_image_path

        db.commit()
        db.refresh(post)
        return post    