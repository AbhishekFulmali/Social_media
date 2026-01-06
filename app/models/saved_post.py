from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from app.core.database import Base

class SavedPost(Base):
    __tablename__ = "saved_posts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)

    __table_args__ = (
        UniqueConstraint("user_id", "post_id", name="uq_user_saved_post"),
    )
