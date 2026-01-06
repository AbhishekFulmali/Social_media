from pydantic import BaseModel
from datetime import datetime

# -------------------------
# Request schema (CREATE)
# -------------------------
class PostCreateSchema(BaseModel):
    content: str


# -------------------------
# Response schema
# -------------------------
class PostResponseSchema(BaseModel):
    id: int
    user_id: int
    content: str
    image_url: str | None
    created_at: datetime
    likes_count: int
    is_liked: bool

    class Config:
        from_attributes = True


class PostUpdateSchema(BaseModel):
    content: str