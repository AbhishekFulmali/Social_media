from sqlalchemy.orm import Session
from app.models.notification import Notification
from app.models.user import UserModel
class NotificationRepository:

    @staticmethod
    def create(
        db: Session,
        user_id: int,
        sender_id: int | None,
        type: str,
        message: str,
        reference_id: int | None = None
    ):
        notification = Notification(
            user_id=user_id,
            sender_id=sender_id,
            type=type,
            message=message,
            reference_id=reference_id
        )
        db.add(notification)
        db.commit()
        db.refresh(notification)
        return notification

    @staticmethod
    def get_user_notifications(db: Session, user_id: int):
        return (
            db.query(Notification, UserModel)
            .outerjoin(UserModel, UserModel.id == Notification.sender_id)
            .filter(Notification.user_id == user_id)
            .order_by(Notification.created_at.desc())
            .all()
        )

    @staticmethod
    def mark_as_read(db: Session, notification_id: int, user_id: int):
        db.query(Notification).filter(
            Notification.id == notification_id,
            Notification.user_id == user_id
        ).update({"is_read": True})
        db.commit()

    
    @staticmethod
    def delete_by_reference(
        db: Session,
        user_id: int,
        type: str,
        reference_id: int
    ):
        db.query(Notification).filter(
            Notification.user_id == user_id,
            Notification.type == type,
            Notification.reference_id == reference_id
        ).delete()
        db.commit()