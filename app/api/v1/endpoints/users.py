from app.schemas.user import UserCreate,UserResponse
from fastapi import APIRouter,Depends,HTTPException
from app.core.security import hash_password
from app.models.user import User
from sqlalchemy.orm import Session
from app.api.deps import get_db,get_current_user
router=APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.post("/",response_model=UserResponse,status_code=201)
def post_user(data:UserCreate,db:Session=Depends(get_db)):
    user=db.query(User).filter(
        User.email==data.email
    ).first()
    if user is not None:
        raise HTTPException(status_code=409,detail="Email already registered")
    new_user=User(username=data.username,email=data.email,hashed_password=hash_password(data.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/me",response_model=UserResponse)
def read_me(current_user:User=Depends(get_current_user)):
    return current_user