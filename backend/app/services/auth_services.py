from passlib.context import CryptContext
import os
import jwt 
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from schema.user import User, UserInDB, TokenData
from db.crud import get_user, get_user_by_email
from db import get_db

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = 'HS256'
oauth2_scheme = OAuth2PasswordBearer(tokenUrl= "token")
pwd_context = CryptContext(schemes=["bcrypt"], deprecated= "auto")

def verify_password(plain_password, hashed_password):
  return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password : str):
  return pwd_context.hash(password)

def authenticate_user(db: Session, username: str, password: str):
  user = get_user(db = db, username=username)
  if not user:
    return False
  if not verify_password(password, user.hashed_password):
    return False
  return user

def create_access_token(data: dict, expires_delta : timedelta | None = None):
  to_encode = data.copy()
  if expires_delta:
    expire = datetime.now(timezone.utc) + expires_delta
  else: 
    expire = datetime.now(timezone.utc) + timedelta(15)
  to_encode.update({"exp" : expire})
  encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
  return encoded_jwt

async def get_current_user(token : Annotated[str, Depends(oauth2_scheme)], db: Session = Depends(get_db) ):
  credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
          )
  try:
    payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)
    username = payload.get("sub")
    if username is None:
      raise credentials_exception
    token_data = TokenData(username=username)
  except InvalidTokenError:
    raise credentials_exception
  user = get_user(db= db, username= token_data.username )
  if username is None:
      raise credentials_exception
  return user
  
async def get_current_active_user(current_user: Annotated[User, Depends(get_current_user)],):
  if current_user.disabled:
    raise HTTPException(status_code=400, detail="Inactive user")
  return current_user