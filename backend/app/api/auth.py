from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.services.auth_service import register_user, login_user
from app.schemas.user import UserCreate
from app.core.database import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    return register_user(db, user.role, user.email, user.password)


# ✅ NEW LOGIN (JSON based)
@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):
    return login_user(db, user.email, user.password)