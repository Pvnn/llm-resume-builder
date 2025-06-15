from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
import os
from dotenv import load_dotenv
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, echo=True)

session = sessionmaker(engine, expire_on_commit=False)

def get_db():
  db = session()
  try:
    yield db
  finally:
    db.close()

class Base(DeclarativeBase):
    pass
