from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import UserModel
from app.models.follow import Follow
from app.repositories.stats_repository import StatsRepository

class StatsService:

    @staticmethod
    def get_profile_stats(
        db: Session,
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

        # 🔐 Privacy enforcement
        if profile_user.is_private and profile_user.id != viewer.id:
            is_follower = db.query(Follow).filter(
                Follow.follower_id == viewer.id,
                Follow.following_id == profile_user.id
            ).first()

            if not is_follower:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="This account is private"
                )

        return {
            "user_id": profile_user.id,
            "posts_count": StatsRepository.posts_count(db, profile_user.id),
            "followers_count": StatsRepository.followers_count(db, profile_user.id),
            "following_count": StatsRepository.following_count(db, profile_user.id),
            "likes_count": StatsRepository.likes_count(db, profile_user.id),
        }
