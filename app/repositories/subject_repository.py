from sqlalchemy.orm import Session
from app.models.subject import SubjectModel

class SubjectRepository:

    def get_by_name(self, db: Session, name: str):
        return db.query(SubjectModel).filter(SubjectModel.name == name).first()

    def create(self, db: Session, subject: SubjectModel):
        db.add(subject)
        db.commit()
        db.refresh(subject)
        return subject
