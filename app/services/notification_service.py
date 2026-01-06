from sqlalchemy.orm import Session
from app.repositories.notification_repository import NotificationRepository

class NotificationService:


    @staticmethod
    def notify(
        db: Session,
        user_id: int,
        sender_id: int | None,
        type: str,
        message: str,
        reference_id: int | None = None
    ):
        """
        Create a notification.
        Used by follow, like, comment services.
        """
        return NotificationRepository.create(
            db=db,
            user_id=user_id,
            sender_id=sender_id,
            type=type,
            message=message,
            reference_id=reference_id
        )

    @staticmethod
    def get_notifications(db: Session, current_user):
        rows = NotificationRepository.get_user_notifications(
            db, current_user.id
        )

        response = []

        for notification, sender in rows:
            response.append({
                "id": notification.id,
                "type": notification.type,
                "message": notification.message,
                "is_read": notification.is_read,
                "created_at": notification.created_at,
                "follow_id": notification.reference_id,
                "sender": (
                    {
                        "id": sender.id,
                        "username": sender.username,
                        "profile_photo": sender.profile_photo
                    }
                    if sender else None
                )
            })

        return response


    @staticmethod
    def mark_as_read(db: Session, notification_id: int, current_user):
        NotificationRepository.mark_as_read(
            db,
            notification_id,
            current_user.id
        )