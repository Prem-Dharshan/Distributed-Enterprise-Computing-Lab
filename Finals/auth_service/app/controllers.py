from auth_service.app.schemas import SignInRequest, SignOutResponse, UserCreate, UserResponse, VerifyUserRequest, VerifyUserResponse
from auth_service.app.services import create_user, get_user_profile, promote_to_admin, sign_in_user, verify_user_by_id
from auth_service.app.database import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter()


@router.get("/")
async def root():
    return {"message": "Welcome to the Auth Service"}


@router.get("/health")
async def health_check():
    return {"status": "Service is Healthy"}


@router.post("/signup", response_model=UserResponse)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user)


@router.post("/signin", response_model=UserResponse)
def signin(creds: SignInRequest, db: Session = Depends(get_db)):
    return sign_in_user(db, creds)


@router.post("/signout", response_model=SignOutResponse)
def signout():
    return {"message": "Successfully signed out."}


@router.post("/verify", response_model=VerifyUserResponse)
def verify_user(payload: VerifyUserRequest, db: Session = Depends(get_db)):
    return verify_user_by_id(db, payload.user_id)


@router.get("/me", response_model=UserResponse)
def get_me(user_id: int, db: Session = Depends(get_db)):
    return get_user_profile(db, user_id)


@router.get("/admin/create", response_model=UserResponse)
def get_me_admin(user_id: int, db: Session = Depends(get_db)):
    return promote_to_admin(db, user_id)
