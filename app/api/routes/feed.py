from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.roles import require_user
from app.models.user import UserModel
from app.schemas.post import PostResponseSchema
from app.services.feed_service import FeedService

router = APIRouter(prefix="/feed", tags=["Feed"])

@router.get("/", response_model=list[PostResponseSchema])
def get_feed(
    limit: int = Query(20, le=50),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return FeedService.get_feed(db, current_user, limit, offset)
