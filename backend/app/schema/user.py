from typing import Annotated
from pydantic import BaseModel


class User(BaseModel):
  username : str
  email : str | None = None
  name : str| None = None
  disabled : bool | None = None

class UserInDB(User):
  hashed_password : str 

class Token(BaseModel):
  access_token : str
  token_type : str

class TokenData(BaseModel):
  username : str | None = None

class UserCreate(BaseModel):
  username : str
  email : str | None = None
  name : str| None = None
  password : str