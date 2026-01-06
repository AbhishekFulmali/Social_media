from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.notification_service import NotificationService

from app.core.database import get_db
from app.core.roles import require_user
from app.models.user import UserModel
from app.schemas.notification import NotificationResponse

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.get("/")
def get_notifications(
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return NotificationService.get_notifications(db, current_user)


@router.post("/{notification_id}/read")
def mark_notification_as_read(
    notification_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    NotificationService.mark_as_read(
        db,
        notification_id,
        current_user    
    )
    return {"detail": "Notification marked as read"}