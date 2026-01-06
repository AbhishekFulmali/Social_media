from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    bio: str | None = None

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role: str
    is_private: bool
    bio: str | None
    profile_photo: str | None

    class Config:
        from_attributes = True

class RefreshTokenRequest(BaseModel):
    refresh_token: str

class AuthResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserResponse

class TokenRefreshResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class PaginationMeta(BaseModel):
    total: int
    skip: int
    limit: int


class PaginatedUsersResponse(BaseModel):
    data: list[UserResponse]
    pagination: PaginationMeta


class UserUpdateSchema(BaseModel):
    username: str | None = None
    bio: str | None = None
    is_private: bool | None = None