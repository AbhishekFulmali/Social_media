from sqlalchemy.orm import Session
from app.models.subject import SubjectModel
from app.models.user import UserModel

class UserRepository:

    def get_by_username(self, db: Session, username: str):
        return db.query(UserModel).filter(UserModel.username == username).first()

    def create(self, db: Session, user: UserModel):
        db.add(user)
        db.commit()
        db.refresh(user)
        return user


