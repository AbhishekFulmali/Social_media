from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.roles import require_user
from app.models.user import UserModel
from app.schemas.user import UserResponse
from app.schemas.post import PostResponseSchema
from app.services.search_service import SearchService

router = APIRouter(prefix="/search", tags=["Search"])

@router.get("/users", response_model=list[UserResponse])
def search_users(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, le=50),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return SearchService.users(db, current_user, q, limit)


@router.get("/posts", response_model=list[PostResponseSchema])
def search_posts(
    q: str = Query(..., min_length=1),
    limit: int = Query(20, le=50),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return SearchService.posts(db, current_user, q, limit)
