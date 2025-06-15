from fastapi import FastAPI
from contextlib import asynccontextmanager 
from routers import resume, llm, user, auth
from db import engine
from db.models import Base
from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
  with engine.begin() as conn:
    Base.metadata.create_all(conn)
  yield
origins = [
    "http://localhost:5173",
]
app = FastAPI(lifespan=lifespan)
app.include_router(resume.router)
app.include_router(llm.router)
app.include_router(user.router)
app.include_router(auth.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




