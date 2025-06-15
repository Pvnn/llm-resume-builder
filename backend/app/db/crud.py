from sqlalchemy.orm import Session
from db.models import User
from schema.user import UserCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated= "auto")

def get_user(db: Session, username: str):
  return db.query(User).filter(User.username==username).first()

def get_user_by_email(db: Session, email : str):
  return db.query(User).filter(User.email == email)

def create_user(db: Session, user: UserCreate):
  hashed_password = pwd_context.hash(user.password)
  new_user = User(
    username = user.username,
    email = user.email,
    name = user.name ,
    hashed_password = hashed_password,
    disabled = False
  )
  db.add(new_user)
  db.commit()
  db.refresh(new_user)
  return new_user