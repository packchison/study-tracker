from fastapi import APIRouter,Depends,HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from app.api.deps import get_db
from sqlalchemy.orm import Session
from app.core.security import create_access_token,verify_password
from app.models.user import User
from app.schemas.auth import Token

router=APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@router.post("/login",response_model=Token)
def post_login(form:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user=db.query(User).filter(
        form.username==User.email
    ).first()
    if user is None or not verify_password(form.password,user.hashed_password):
        raise HTTPException(status_code=401,detail="Incorrect email or password",headers={"WWW-Authenticate": "Bearer"})
    access_token=create_access_token(user.id)
    return {
        "access_token":access_token,
        "token_type":"bearer"
    }
    