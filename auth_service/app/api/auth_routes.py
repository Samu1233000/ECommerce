from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserResponse
from app.database.db_session import get_db
from app.services.auth_service import AuthService
router = APIRouter()

@router.get("/healthCheck")
def health_check():
    return {"status": "Auth service active"}

@router.post(path="/signup", response_model=UserResponse)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    new_user = auth_service.signup(user.email, user.password)
    return new_user