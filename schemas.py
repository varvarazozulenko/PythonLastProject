from datetime import datetime
from pydantic import BaseModel, Field, EmailStr, ConfigDict
from models import UserRole

class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)

class UserRoleUpdate(BaseModel):
    role: UserRole

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: UserRole
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str


class PostCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)


class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    user_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)