from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.roles import require_user
from app.models.user import UserModel
from app.schemas.stats import ProfileStatsResponse
from app.services.stats_service import StatsService

router = APIRouter(prefix="/users", tags=["Stats"])

@router.get("/{user_id}/stats", response_model=ProfileStatsResponse)
def get_user_stats(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return StatsService.get_profile_stats(
        db=db,
        profile_user_id=user_id,
        viewer=current_user
    )
