from http.client import HTTPException

from alembic.util import status
from fastapi import HTTPException, status
from sqlalchemy.orm import session
from starlette.status import HTTP_500_INTERNAL_SERVER_ERROR

from app.models.user import User
from app.utils.security import hash_password

class AuthService:
    def __init__(self, db: session):
        self.db = db

    def signup(self, email: str, password: str) -> User:
        try:
            existing_user = self.db.query(User).filter(User.email == email).first()
            if existing_user:
                raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,
                                    detail="Email already registered")

            hashed_password = hash_password(password)
            db_user = User(email=email, password=hashed_password)
            self.db.add(db_user)
            self.db.commit()
            self.db.refresh(db_user)
            return db_user
        except HTTPException as he:
            raise he
        except Exception as e:
            self.db.rollback()
            raise HTTPException(status_code=HTTP_500_INTERNAL_SERVER_ERROR,
                                detail=f"Failed to create user for email : {email}, Error : {str(e)}")

