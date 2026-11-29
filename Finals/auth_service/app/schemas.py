from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    dob: date
    is_active: bool = True

    class Config:
        from_attributes = True

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    dob: date
    is_active: bool = True
    is_admin: bool = False

    class Config:
        from_attributes = True

class SignInRequest(BaseModel):
    email: str
    password: str

class SignOutResponse(BaseModel):
    message: str

class VerifyUserRequest(BaseModel):
    user_id: Optional[int]

class VerifyUserResponse(BaseModel):
    exists: bool
    user_id: Optional[int]
