from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.models.users import User
from core.security import get_password_hash, create_access_token # Change this
class AuthService:
    @staticmethod
    def register(db: Session, email: str, password: str, role: str):
        existing_user = db.query(User).filter(User.email == email).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="User already exists")
        hashed_password = get_password_hash(password)
        user = User(email=email, hashed_password=hashed_password, role=role)
        db.add(user)
        db.commit()
        db.refresh(user)

        token = create_access_token({"sub": user.id, "role": user.role})
        return {"access_token": token, "token_type": "bearer"}

    @staticmethod
    def login(db: Session, email: str, password: str):
        user = db.query(User).filter(User.email == email).first()
        if not user or not user.verify_password(password):
            raise HTTPException(status_code=401, detail="Invalid credentials")

        token = create_access_token({"sub": user.id, "role": user.role})
        return {"access_token": token, "token_type": "bearer"}

