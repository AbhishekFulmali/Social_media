from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from FastApi_backend.app.api.deps import get_current_user
from app.schemas.subject import SubjectSchema
from app.services.subject_service import SubjectService
from app.api.deps import get_db
router = APIRouter(prefix="/subjects", tags=["Subjects"])
subject_service = SubjectService()

@router.post("/", response_model=SubjectSchema)
def create_subject(name: str, description: str, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    
    subject = subject_service.create_subject(db, name, description)
    if not subject:
        raise HTTPException(status_code=400, detail="Subject could not be created")
    return subject

@router.get("/{name}", response_model=SubjectSchema)
def get_subject(name: str, db: Session = Depends(get_db)):
    subject = subject_service.get_subject_by_name(db, name)
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found")
    return subject
