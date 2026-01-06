from sqlalchemy.orm import Session
from sqlalchemy import func, case

from app.models.post import Post
from app.models.post_like import PostLike
from app.models.follow import Follow


class FeedRepository:

    @staticmethod
    def get_feed(
        db: Session,
        user_id: int,
        limit: int = 20,
        offset: int = 0
    ):
        # users I follow
        following_subq = (
            db.query(Follow.following_id)
            .filter(Follow.follower_id == user_id)
            .subquery()
        )

        # likes count per post
        likes_count_subq = (
            db.query(
                PostLike.post_id,
                func.count(PostLike.id).label("likes_count")
            )
            .group_by(PostLike.post_id)
            .subquery()
        )

        # is liked by current user
        is_liked_case = case(
            (PostLike.user_id == user_id, True),
            else_=False
        )

        return (
            db.query(
                Post.id,
                Post.user_id,
                Post.content,
                Post.image_url,
                Post.created_at,
                func.coalesce(
                    likes_count_subq.c.likes_count, 0
                ).label("likes_count"),
                func.max(is_liked_case).label("is_liked")
            )
            .outerjoin(likes_count_subq, Post.id == likes_count_subq.c.post_id)
            .outerjoin(PostLike, PostLike.post_id == Post.id)
            .filter(
                (Post.user_id == user_id) |
                (Post.user_id.in_(following_subq))
            )
            .group_by(Post.id)
            .order_by(Post.created_at.desc())
            .limit(limit)
            .offset(offset)
            .all()
        )
