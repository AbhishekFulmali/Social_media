from pydantic import BaseModel

class ProfileStatsResponse(BaseModel):
    user_id: int
    posts_count: int
    followers_count: int
    following_count: int
    likes_count: int
