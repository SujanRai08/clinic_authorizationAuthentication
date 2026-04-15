from core.database import sessionLocal
from sqlalchemy.orm import Session
from typing import Generator
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from src.models.patients import Patient
from src.models.users import User
from fastapi import Depends,HTTPException
from jose import jwt,JWTError
from core.config import SECRET_KEY,ACCESS_TOKEN_EXPIRE_MINUTES,ALGORITHM


def get_db() -> Generator[Session,None,None]:
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

bearer_scheme = HTTPBearer()

# Get current user
# core.dependencies

# core.dependencies

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    print(f"DEBUG: Token received is: {token}")
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # 1. Get sub and cast to string/int safely
        user_id_str: str = payload.get("sub")
        if user_id_str is None:
            raise HTTPException(status_code=401, detail="Token missing subject")
        
        # 2. Query using the correct type (int)
        user = db.query(User).filter(User.id == int(user_id_str)).first()
        
        if user is None:
            raise HTTPException(status_code=401, detail="User no longer exists")
            
        return user
        
    except JWTError as e:
        # This will tell you if it's expired or has an invalid signature
        raise HTTPException(status_code=401, detail=f"Could not validate credentials: {str(e)}")
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid user ID format")
    
# Require admin
def require_admin(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin only")
    return user
