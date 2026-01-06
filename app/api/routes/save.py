from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.roles import require_user
from app.models.user import UserModel
from app.schemas.save import SaveResponse
from app.services.save_service import SaveService

router = APIRouter(prefix="/posts", tags=["Save"])

@router.post("/{post_id}/save", response_model=SaveResponse)
def toggle_save(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return SaveService.toggle_save(db, current_user, post_id)
