from sqlalchemy import Column, Integer, String, Boolean
from app.core.database import Base

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), default="user")
    is_private = Column(Boolean, default=False)
    bio = Column(String(250))
    profile_photo = Column(String(255))
