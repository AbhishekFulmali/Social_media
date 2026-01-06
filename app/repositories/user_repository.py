from sqlalchemy.orm import Session
from app.models.user import UserModel

class UserRepository:

    @staticmethod
    def get_by_username(db: Session, username: str):
        return db.query(UserModel).filter(UserModel.username == username).first()

    @staticmethod
    def create(db: Session, user: UserModel):
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def get_by_id(db: Session, user_id: int):
        return db.query(UserModel).filter(UserModel.id == user_id).first()

    def getall(
        self,
        db: Session,
        current_user_id: int,
        skip: int = 0,
        limit: int = 10
    ):
        return (
            db.query(UserModel)
            .filter(UserModel.id != current_user_id)   # 👈 EXCLUDE SELF
            .offset(skip)
            .limit(limit)
            .all()
        )

    def count(self, db: Session, current_user_id: int) -> int:
        return (
            db.query(UserModel)
            .filter(UserModel.id != current_user_id)
            .count()
        )



    @staticmethod
    def update_profile(
        db: Session,
        user_id: int,
        username: str | None = None,
        bio: str | None = None,
        is_private: bool | None = None
    ):
        user = UserRepository.get_by_id(db, user_id)

        if not user:
            return None

        if username is not None:
            user.username = username
        if bio is not None:
            user.bio = bio
        if is_private is not None:
            user.is_private = is_private

        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def update_profile_photo(
        db: Session,
        user_id: int,
        photo_path: str
    ):
        user = UserRepository.get_by_id(db, user_id)

        if not user:
            return None

        user.profile_photo = photo_path
        db.commit()
        db.refresh(user)
        return user  