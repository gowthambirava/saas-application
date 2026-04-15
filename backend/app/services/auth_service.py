from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.user import User
from app.models.subscription import Subscription
from app.core.security import hash_password, verify_password, create_access_token


def register_user(db: Session,role: str,  email: str, password: str):
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        email=email,
        password=hash_password(password),
        role=role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # ✅ Create subscription
    new_subscription = Subscription(
        user_id=new_user.id,
        plan="free",
        status="active"
    )
    db.add(new_subscription)
    db.commit()

    return new_user


def login_user(db: Session, user):
    db_user = db.query(User).filter(User.email == user["email"]).first()

    if not db_user or not verify_password(user["password"], db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"user_id": db_user.id})

    return {
        "access_token": token,
        "token_type": "bearer"
    }