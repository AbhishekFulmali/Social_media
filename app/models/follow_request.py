from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from app.core.database import Base

class FollowRequest(Base):
    __tablename__ = "follow_requests"

    id = Column(Integer, primary_key=True, index=True)
    requester_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    target_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    __table_args__ = (
        UniqueConstraint("requester_id", "target_id", name="uq_request_target"),
    )
