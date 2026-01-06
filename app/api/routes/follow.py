from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.roles import require_user
from app.models.user import UserModel
from app.services.follow_service import FollowService
from app.schemas.follow import FollowResponse

router = APIRouter(prefix="/follow", tags=["Follow"])

@router.post("/{user_id}", response_model=FollowResponse)
def follow_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return FollowService.follow(db, current_user, user_id)


@router.post("/accept/{requester_id}", response_model=FollowResponse)
def accept_request(
    requester_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return FollowService.accept(db, current_user, requester_id)


@router.post("/reject/{requester_id}", response_model=FollowResponse)
def reject_request(
    requester_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return FollowService.reject(db, current_user, requester_id)


@router.delete("/{user_id}", response_model=FollowResponse)
def unfollow(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return FollowService.unfollow(db, current_user, user_id)
