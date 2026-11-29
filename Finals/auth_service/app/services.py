from datetime import datetime
from typing import Optional
from fastapi import HTTPException
from sqlalchemy.orm import Session
from auth_service.app.models import User
from auth_service.app.schemas import SignInRequest, UserCreate

def create_user(db: Session, user: UserCreate):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(403, detail="Email already registered")
    
    if db.query(User).filter(User.username == user.username).first():
        raise HTTPException(403, detail="Username already registered")

    today = datetime.utcnow().date()

    if user.dob > today:
        raise HTTPException(400, detail="User is not born yet")
    
    age = (today - user.dob).days // 365
    if age < 18:
        raise HTTPException(400, detail="User is under 18 years old")

    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def sign_in_user(db: Session, creds: SignInRequest):
    user = db.query(User).filter(User.email == creds.email).first()
    if not user or user.password != creds.password:
        raise HTTPException(401, detail="Invalid credentials")
    return user


def verify_user_by_id(db: Session, user_id: Optional[int]):
    if user_id is None:
        return {"exists": False, "user_id": None}
    
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        return {"exists": True, "user_id": user.id}
    return {"exists": False, "user_id": None}


def get_user_profile(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, detail="User not found")
    return user


def promote_to_admin(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, detail="User not found")
    
    user.is_admin = True
    db.commit()
    db.refresh(user)
    return user
