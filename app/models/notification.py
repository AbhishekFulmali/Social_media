from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from datetime import datetime
from app.core.database import Base

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)     # receiver
    sender_id = Column(Integer, ForeignKey("users.id"), nullable=True)    # who triggered
    type = Column(String(50), nullable=False)                             # follow_request, like, comment
    reference_id = Column(Integer, nullable=True)                         # follow_id, post_id, comment_id

    message = Column(String(255), nullable=False)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
