from sqlalchemy.orm import Session
from sqlalchemy import func, case

from app.models.user import UserModel
from app.models.post import Post
from app.models.post_like import PostLike
from app.models.follow import Follow


class SearchRepository:

    # 🔍 SEARCH USERS
    @staticmethod
    def search_users(
        db: Session,
        current_user_id: int,
        q: str,
        limit: int = 20
    ):
        return (
            db.query(UserModel)
            .filter(
                UserModel.username.ilike(f"%{q}%"),
                UserModel.id != current_user_id
            )
            .limit(limit)
            .all()
        )

    # 🔍 SEARCH POSTS (WITH LIKES + PRIVACY)
    @staticmethod
    def search_posts(
        db: Session,
        current_user_id: int,
        q: str,
        limit: int = 20
    ):
        # users I follow
        following_subq = (
            db.query(Follow.following_id)
            .filter(Follow.follower_id == current_user_id)
            .subquery()
        )

        # likes count
        likes_count_subq = (
            db.query(
                PostLike.post_id,
                func.count(PostLike.id).label("likes_count")
            )
            .group_by(PostLike.post_id)
            .subquery()
        )

        # is liked
        is_liked_case = case(
            (PostLike.user_id == current_user_id, True),
            else_=False
        )

        return (
            db.query(
                Post.id,
                Post.user_id,
                Post.content,
                Post.image_url,
                Post.created_at,
                func.coalesce(likes_count_subq.c.likes_count, 0).label("likes_count"),
                func.max(is_liked_case).label("is_liked")
            )
            .outerjoin(likes_count_subq, Post.id == likes_count_subq.c.post_id)
            .outerjoin(PostLike, PostLike.post_id == Post.id)
            .filter(
                Post.content.ilike(f"%{q}%"),
                (
                    (Post.user_id == current_user_id) |
                    (Post.user_id.in_(following_subq))
                )
            )
            .group_by(Post.id)
            .order_by(Post.created_at.desc())
            .limit(limit)
            .all()
        )
