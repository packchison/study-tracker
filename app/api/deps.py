from app.database import SessionLocal
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException
from sqlalchemy.orm import Session
from app.core.security import decode_access_token
from app.models.user import User
import jwt


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

def get_db():
    session=SessionLocal()
    try:
        yield session
    finally:
        session.close()


def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db))-> User:
    try:
        user_id=decode_access_token(token)
    except (jwt.InvalidTokenError, KeyError, ValueError):
        raise HTTPException(401, "Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})
    user=db.get(User,user_id)
    if user is None:
        raise HTTPException(401, "Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})
    return user


