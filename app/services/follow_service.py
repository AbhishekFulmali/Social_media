from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import UserModel
from app.repositories.follow_repository import FollowRepository
from app.repositories.follow_request_repository import FollowRequestRepository
from app.repositories.notification_repository import NotificationRepository
from app.services.notification_service import NotificationService


class FollowService:

    @staticmethod
    def follow(db: Session, current_user: UserModel, target_user_id: int):
        if current_user.id == target_user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot follow yourself"
            )

        target_user = db.query(UserModel).filter(
            UserModel.id == target_user_id
        ).first()

        if not target_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        if FollowRepository.is_following(
            db, current_user.id, target_user_id
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Already following"
            )

        # 🌍 PUBLIC ACCOUNT → DIRECT FOLLOW
        if not target_user.is_private:
            follow = FollowRepository.create(
                db, current_user.id, target_user_id
            )

            NotificationService.notify(
                db=db,
                user_id=target_user_id,
                sender_id=current_user.id,
                type="follow",
                message=f"{current_user.username} started following you",
                reference_id=follow.id
            )

            return {"message": "Followed successfully"}

        # 🔒 PRIVATE ACCOUNT → FOLLOW REQUEST
        if FollowRequestRepository.exists(
            db, current_user.id, target_user_id
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Request already sent"
            )

        follow_request = FollowRequestRepository.create(
            db, current_user.id, target_user_id
        )

        NotificationService.notify(
            db=db,
            user_id=target_user_id,
            sender_id=current_user.id,
            type="follow_request",
            message=f"{current_user.username} sent you a follow request",
            reference_id=follow_request.id
        )

        return {"message": "Follow request sent"}

    @staticmethod
    def accept(db: Session, current_user: UserModel, requester_id: int):
        follow_request = FollowRequestRepository.get(
            db, requester_id, current_user.id
        )

        if not follow_request:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Request not found"
            )

        # delete follow request
        FollowRequestRepository.delete(
            db, requester_id, current_user.id
        )

        # delete follow-request notification
        NotificationRepository.delete_by_reference(
            db=db,
            user_id=current_user.id,
            type="follow_request",
            reference_id=follow_request.id
        )

        follow = FollowRepository.create(
            db, requester_id, current_user.id
        )

        NotificationService.notify(
            db=db,
            user_id=requester_id,
            sender_id=current_user.id,
            type="follow_accept",
            message=f"{current_user.username} accepted your follow request",
            reference_id=follow.id
        )

        return {"message": "Follow request accepted"}

    @staticmethod
    def reject(db: Session, current_user: UserModel, requester_id: int):
        follow_request = FollowRequestRepository.get(
            db, requester_id, current_user.id
        )

        if not follow_request:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Request not found"
            )

        # delete follow request
        FollowRequestRepository.delete(
            db, requester_id, current_user.id
        )

        # delete related notification
        NotificationRepository.delete_by_reference(
            db=db,
            user_id=current_user.id,
            type="follow_request",
            reference_id=follow_request.id
        )

        return {"message": "Follow request rejected"}

    @staticmethod
    def unfollow(db: Session, current_user: UserModel, target_user_id: int):
        FollowRepository.delete(
            db, current_user.id, target_user_id
        )
        return {"message": "Unfollowed successfully"}
