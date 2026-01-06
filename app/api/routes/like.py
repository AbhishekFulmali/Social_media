from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.roles import require_user
from app.models.user import UserModel
from app.schemas.like import LikeResponse
from app.services.like_service import LikeService

router = APIRouter(prefix="/posts", tags=["Likes"])

@router.post("/{post_id}/like", response_model=LikeResponse)
def toggle_like(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return LikeService.toggle_like(db, current_user, post_id)

