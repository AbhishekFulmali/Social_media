from sqlalchemy.orm import Session
from app.repositories.subject_repository import SubjectRepository
from app.models.subject import SubjectModel

class SubjectService:
    def __init__(self):
        self.repo = SubjectRepository()

    def create_subject(self, db: Session, name: str, description: str):
        subject = SubjectModel(name=name, description=description)
        return self.repo.create(db, subject)

    def get_subject_by_name(self, db: Session, name: str):
        return self.repo.get_by_name(db, name)