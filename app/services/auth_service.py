from sqlalchemy.orm import Session
from app.utils.file_upload import delete_image
from app.utils.file_upload import save_image
from app.repositories.user_repository import UserRepository
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token
)
from app.models.user import UserModel
from fastapi import UploadFile, HTTPException, status

class AuthService:
    def __init__(self):
        self.repo = UserRepository()

    # ------------------
    # REGISTER
    # ------------------
    def register(self, db: Session, data):
        user = UserModel(
            username=data.username,
            email=data.email,
            hashed_password=hash_password(data.password),
            bio=data.bio,
            role="user",
            is_private=False  # 🔑 DEFAULT PUBLIC
            
        )
        return self.repo.create(db, user)

    # ------------------
    # LOGIN
    # ------------------
    def login(self, db: Session, username: str, password: str):
        user = self.repo.get_by_username(db, username)

        if not user or not verify_password(password, user.hashed_password):
            return None

        token = create_access_token(
            {
                "sub": str(user.id),
                "role": user.role
            }
        )
        refresh_token = create_refresh_token(
            {
                "sub": str(user.id),
                "role": user.role
            }
        )

        return {
            "access_token": token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
                "is_private": user.is_private,
                "bio": user.bio,
                "profile_photo": user.profile_photo
            }
        }

    @staticmethod
    def upload_profile_photo(
        db: Session,
        current_user: UserModel,
        file: UploadFile
    ):
        photo_path = save_image(file, "profile")

        user = db.query(UserModel).filter(
            UserModel.id == current_user.id
        ).first()

        user.profile_photo = photo_path
        db.commit()
        db.refresh(user)

        return {
            "message": "Profile photo updated",
            "profile_photo": user.profile_photo
        }

    @staticmethod
    def get_all_users(

        self,
        db: Session,
        current_user: UserModel,
        skip: int,
        limit: int
    ):
        users = self.repo.getall(
            db=db,
            current_user_id=current_user.id,
            skip=skip,
            limit=limit
        )

        total = self.repo.count(
            db=db,
            current_user_id=current_user.id
        )

        return {
            "data": users,
            "pagination": {
                "total": total,
                "skip": skip,
                "limit": limit
            }
        }


    @staticmethod
    def update_user_profile(
        db: Session,
        current_user: UserModel,
        username: str | None = None,
        bio: str | None = None,
        is_private: bool | None = None
    ):
        user = UserRepository.update_profile(
            db=db,
            user_id=current_user.id,
            username=username,
            bio=bio,
            is_private=is_private
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        return user

    @staticmethod
    def update_profile_photo(
        db: Session,
        current_user: UserModel,
        file: UploadFile
    ):
        # 1️⃣ save new photo
        new_photo_path = save_image(file, "profile")

        # 2️⃣ update DB (re-fetch user inside this session)
        user = UserRepository.update_profile_photo(
            db=db,
            user_id=current_user.id,
            photo_path=new_photo_path
        )

        if not user:
            delete_image(new_photo_path)
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        # 3️⃣ delete old photo AFTER successful DB update
        delete_image(current_user.profile_photo)

        return user