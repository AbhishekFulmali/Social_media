
from fastapi import APIRouter, Depends, HTTPException, status as STATUS, File, UploadFile, Query
from sqlalchemy.orm import Session
from app.schemas.user import UserResponse, UserUpdateSchema

from app.core.roles import require_user
from app.models.user import UserModel
from app.core.security import create_access_token, decode_access_token
from app.schemas.user import RefreshTokenRequest, TokenRefreshResponse, PaginatedUsersResponse,UserCreate, UserLogin, AuthResponse
from app.services.auth_service import AuthService
from app.core.database import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])
service = AuthService()

@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    return service.register(db, user)

@router.post("/login", response_model=AuthResponse)
def login(data: UserLogin, db: Session = Depends(get_db)):
    result = service.login(db, data.username, data.password)
    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return result

@router.post("/refresh", response_model=TokenRefreshResponse)
def refresh_token(data: RefreshTokenRequest):
    payload = decode_access_token(data.refresh_token)

    if not payload or payload.get("type") != "refresh":
        raise HTTPException(
            status_code=STATUS.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )

    user_id = payload.get("sub")
    role = payload.get("role")

    new_access_token = create_access_token({
        "sub": user_id,
        "role": role
    })

    return {
        "access_token": new_access_token,
        "refresh_token": data.refresh_token,
        "token_type": "bearer"
    }


@router.post("/profile-photo")
def upload_profile_photo(

    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return service.upload_profile_photo(db, current_user, file)  


@router.get("/users", response_model=PaginatedUsersResponse)
def get_all_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return AuthService().get_all_users(
        db=db,
        current_user=current_user,
        skip=skip,
        limit=limit
    )




@router.put("/update-profile", response_model=UserResponse)
def update_profile(
    payload: UserUpdateSchema,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return service.update_user_profile(
        db=db,
        current_user=current_user,
        username=payload.username,
        bio=payload.bio,
        is_private=payload.is_private
    )


@router.put("/update-profile-photo", response_model=UserResponse)
def update_profile_photo(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(require_user)
):
    return service.update_profile_photo(
        db=db,
        current_user=current_user,
        file=file
    )