from sqlalchemy import String, ForeignKey, Boolean, JSON, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional
from db import Base

class User(Base):
  __tablename__ = "users"

  id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
  username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
  email : Mapped[str] = mapped_column(String(100), unique=True)
  name : Mapped[Optional[str]]
  user_data : Mapped[dict] = mapped_column(JSON, nullable=True)
  hashed_password : Mapped[str] = mapped_column(String(128))
  disabled: Mapped[bool] = mapped_column(Boolean, default=False)
  resumes : Mapped[list["Resume"]] = relationship(back_populates="user")

class Template(Base):
  __tablename__ = "templates"

  id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
  name: Mapped[str] = mapped_column(String(50))
  latex_source : Mapped[str] = mapped_column(Text)
  schema_metadata : Mapped[dict] = mapped_column(JSON)
  description : Mapped[str] = mapped_column(Text)
  category : Mapped[str] = mapped_column(Text)
  resumes : Mapped[list["Resume"]] = relationship(back_populates="template")

class Resume(Base):
  __tablename__ = "resumes"
  id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
  name: Mapped[str] = mapped_column(String(50))
  rendered_latex : Mapped[str] = mapped_column(Text)
  entered_data : Mapped[dict] = mapped_column(JSON)

  user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
  template_id: Mapped[int] = mapped_column(ForeignKey("templates.id"))

  template : Mapped["Template"] = relationship(back_populates="resumes")
  user : Mapped["User"] = relationship(back_populates="resumes")


