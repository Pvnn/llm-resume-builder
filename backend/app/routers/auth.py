from datetime import timedelta
from fastapi import Depends, HTTPException, status, APIRouter
from sqlalchemy.orm import Session
from db import get_db
from db.crud import get_user, create_user
from typing import Annotated
from schema.user import User, Token, UserCreate
from fastapi.security import OAuth2PasswordRequestForm
from services.auth_services import authenticate_user, create_access_token, get_current_active_user

router = APIRouter(prefix= "/auth", tags=["auth"])
ACCESS_TOKEN_EXPIRE_MINUTES = 30

@router.post("/register", status_code=201, response_model=User)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user(db, username=user.username)
    if db_user:
      raise HTTPException(status_code=400, detail="Username already registered")
    new_user = create_user(db, user)
    return User(
      username=new_user.username,
      email=new_user.email,
      name=new_user.name,
      disabled=new_user.disabled
    )

@router.post('/token', response_model=Token)
async def login(formData : Annotated[OAuth2PasswordRequestForm, Depends()], db: Session = Depends(get_db)):
  user = authenticate_user(db = db, username=formData.username, password=formData.password)
  if not user:
    raise HTTPException(
      status_code= status.HTTP_401_UNAUTHORIZED,
      detail="Incorrect usrname or password",
      headers={"WWW-Authenticate" : "Bearer"}
    )
  access_token_expires = timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)
  access_token = create_access_token(data={"sub" : user.username}, expires_delta= access_token_expires)
  return Token(access_token=access_token, token_type="bearer")
  

@router.get('/protected')
def protected(current_user : Annotated[User, Depends(get_current_active_user)]):
  return {'message': f"Hello user! You're username is {current_user.username}"}

@router.get('/user')
def fetch_user(current_user : Annotated[User, Depends(get_current_active_user)]):
  return {"id" : current_user.id,
          "username" : current_user.username,
          "email" : current_user.email,
          "name" : current_user.name,
          "disabled" : current_user.disabled,
          "user_data" : current_user.user_data
          }