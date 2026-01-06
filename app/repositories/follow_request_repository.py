from sqlalchemy.orm import Session
from app.models.follow_request import FollowRequest


class FollowRequestRepository:

    @staticmethod
    def exists(db: Session, requester_id: int, target_id: int) -> bool:
        return (
            db.query(FollowRequest)
            .filter(
                FollowRequest.requester_id == requester_id,
                FollowRequest.target_id == target_id
            )
            .first()
            is not None
        )

    @staticmethod
    def get(db: Session, requester_id: int, target_id: int):
        return (
            db.query(FollowRequest)
            .filter(
                FollowRequest.requester_id == requester_id,
                FollowRequest.target_id == target_id
            )
            .first()
        )

    @staticmethod
    def create(db: Session, requester_id: int, target_id: int):
        req = FollowRequest(
            requester_id=requester_id,
            target_id=target_id
        )
        db.add(req)
        db.commit()
        db.refresh(req)   # ✅ IMPORTANT
        return req

    @staticmethod
    def delete(db: Session, requester_id: int, target_id: int):
        db.query(FollowRequest).filter(
            FollowRequest.requester_id == requester_id,
            FollowRequest.target_id == target_id
        ).delete()
        db.commit()
