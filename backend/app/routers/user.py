from fastapi import APIRouter, Depends, HTTPException, status
from db import get_db
from sqlalchemy.orm import Session
from db.models import Resume, Template, User
import json
from typing import Annotated
from services.auth_services import get_current_active_user

router = APIRouter(prefix= "/user", tags=["user"])


@router.post('/save')
def save_user_data(input: dict,current_user : Annotated[User, Depends(get_current_active_user)], db: Session = Depends(get_db)):
  user_data = input.get("data", None)
  user_id = current_user.id
  if not current_user:
    raise HTTPException(status_code=401, detail="Not authenticated")
  if not user_data:
    raise HTTPException(status_code=400, detail="user data required")
  user = db.get(User, user_id)
  user.user_data = json.dumps(user_data)
  db.commit()
  db.refresh(user)
  return {"message" : "user data saved successfully"}
